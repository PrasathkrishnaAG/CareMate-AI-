import os
import json
import uuid
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List, Optional

from backend.app.core.database import get_db
from backend.app.core.config import settings
from backend.app.models.wound import WoundScreening
from backend.app.models.user import Patient
from backend.app.schemas.wound import WoundScreeningResponse, ReferenceMatchItem
from backend.app.services.wound_vision import screen_wound_image, load_reference_dataset
from backend.app.services.escalation_service import trigger_wound_concern_escalation

router = APIRouter(prefix="/wound", tags=["Diabetic Wound Screening"])

@router.post("/screen", response_model=WoundScreeningResponse)
async def screen_wound(
    patientId: int = Form(...),
    file: UploadFile = File(...),
    notes: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    patient = db.query(Patient).filter(Patient.patientId == patientId).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    # Validate file extension
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in [".jpg", ".jpeg", ".png", ".webp"]:
        raise HTTPException(status_code=400, detail="Invalid image format. Please upload JPG, PNG, or WEBP.")

    # Save uploaded file
    file_uuid = str(uuid.uuid4())
    filename = f"wound_{patientId}_{file_uuid}{ext}"
    save_path = os.path.join(settings.UPLOAD_DIR, filename)

    contents = await file.read()
    with open(save_path, "wb") as f:
        f.write(contents)

    # Run Vision pipeline
    try:
        screening_data = screen_wound_image(save_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Wound screening processing error: {str(e)}")

    # Check and trigger caregiver escalation if high/critical
    trigger_wound_concern_escalation(
        patient_id=patientId,
        predicted_class=screening_data["predictedClass"],
        urgency_level=screening_data["urgencyLevel"],
        db=db
    )

    # Store screening in database
    db_record = WoundScreening(
        patientId=patientId,
        imagePath=filename,
        predictedClass=screening_data["predictedClass"],
        confidenceScore=screening_data["confidenceScore"],
        urgencyLevel=screening_data["urgencyLevel"],
        screeningResult=screening_data["screeningResult"],
        referenceMatches=json.dumps(screening_data["referenceMatches"]),
        notes=notes
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)

    # Format matches
    ref_matches = [
        ReferenceMatchItem(**m) for m in screening_data.get("referenceMatches", [])
    ]

    return WoundScreeningResponse(
        screeningId=db_record.screeningId,
        patientId=db_record.patientId,
        imagePath=f"/uploads/{filename}",
        screeningDate=db_record.screeningDate,
        predictedClass=db_record.predictedClass,
        confidenceScore=db_record.confidenceScore,
        urgencyLevel=db_record.urgencyLevel,
        screeningResult=db_record.screeningResult,
        notes=db_record.notes,
        qualityCheck=screening_data.get("qualityCheck"),
        referenceMatches=ref_matches,
        clinicalDisclaimer=screening_data["clinicalDisclaimer"]
    )

@router.get("/patient/{patient_id}/history", response_model=List[WoundScreeningResponse])
def get_wound_history(patient_id: int, db: Session = Depends(get_db)):
    records = (
        db.query(WoundScreening)
        .filter(WoundScreening.patientId == patient_id)
        .order_by(WoundScreening.screeningDate.desc())
        .all()
    )

    results = []
    for r in records:
        matches = []
        if r.referenceMatches:
            try:
                raw_matches = json.loads(r.referenceMatches)
                matches = [ReferenceMatchItem(**m) for m in raw_matches]
            except Exception:
                pass

        results.append(WoundScreeningResponse(
            screeningId=r.screeningId,
            patientId=r.patientId,
            imagePath=f"/uploads/{r.imagePath}",
            screeningDate=r.screeningDate,
            predictedClass=r.predictedClass,
            confidenceScore=r.confidenceScore,
            urgencyLevel=r.urgencyLevel or "Low",
            screeningResult=r.screeningResult,
            notes=r.notes,
            referenceMatches=matches
        ))
    return results

@router.get("/reference-dataset")
def get_reference_dataset():
    """Returns curated reference dataset used for similarity matching."""
    return load_reference_dataset()
