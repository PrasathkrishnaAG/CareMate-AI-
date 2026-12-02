"""
CareMate AI — Patient↔Caregiver Link Request API

Endpoints:
  POST   /link/request              Patient sends a link request by caregiver email
  GET    /link/patient/{pid}        Patient checks their current link status + caregiver info
  DELETE /link/patient/{pid}        Patient cancels a pending request or unlinks
  GET    /link/caregiver/{cid}/requests   Caregiver lists all pending requests
  PATCH  /link/requests/{rid}/respond     Caregiver approves or rejects
"""
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel

from backend.app.core.database import get_db
from backend.app.models.user import Patient, Caregiver
from backend.app.models.link_request import LinkRequest

router = APIRouter(prefix="/link", tags=["Patient-Caregiver Linking"])


# ── Schemas ───────────────────────────────────────────────────────────────────

class SendLinkRequest(BaseModel):
    patientId: int
    caregiverEmail: str
    message: Optional[str] = None


class SendLinkRequestById(BaseModel):
    patientId: int
    caregiverId: int
    message: Optional[str] = None


class CaregiverSendLinkRequestById(BaseModel):
    caregiverId: int
    patientId: int
    message: Optional[str] = None


class RespondRequest(BaseModel):
    action: str   # "approved" | "rejected"


class LinkRequestOut(BaseModel):
    requestId: int
    patientId: int
    caregiverId: int
    status: str
    initiatedBy: str = "patient"
    message: Optional[str]
    createdAt: datetime
    respondedAt: Optional[datetime]
    patientName: Optional[str] = None
    patientAge: Optional[int] = None
    caregiverName: Optional[str] = None
    caregiverEmail: Optional[str] = None
    caregiverPhone: Optional[str] = None
    caregiverRelation: Optional[str] = None

    class Config:
        from_attributes = True


class PatientLinkStatus(BaseModel):
    linked: bool
    caregiverId: Optional[int]
    caregiverName: Optional[str]
    caregiverEmail: Optional[str]
    caregiverPhone: Optional[str]
    caregiverRelation: Optional[str]
    pendingRequestId: Optional[int]
    pendingStatus: Optional[str]


# ── Helper ────────────────────────────────────────────────────────────────────

def _req_to_out(req: LinkRequest) -> LinkRequestOut:
    return LinkRequestOut(
        requestId=req.requestId,
        patientId=req.patientId,
        caregiverId=req.caregiverId,
        status=req.status,
        initiatedBy=getattr(req, "initiatedBy", "patient") or "patient",
        message=req.message,
        createdAt=req.createdAt,
        respondedAt=req.respondedAt,
        patientName=req.patient.name if req.patient else None,
        patientAge=req.patient.age if req.patient else None,
        caregiverName=req.caregiver.name if req.caregiver else None,
        caregiverEmail=req.caregiver.email if req.caregiver else None,
        caregiverPhone=req.caregiver.phone if req.caregiver else None,
        caregiverRelation=req.caregiver.relation if req.caregiver else None,
    )


# ── PATIENT: send a request ───────────────────────────────────────────────────

@router.post("/request", response_model=LinkRequestOut, status_code=201)
def send_link_request(payload: SendLinkRequest, db: Session = Depends(get_db)):
    """
    Patient sends a connection request to a caregiver by their email address.
    The caregiver must already have a registered account.
    """
    patient = db.query(Patient).filter(Patient.patientId == payload.patientId).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found.")

    cg = db.query(Caregiver).filter(Caregiver.email == payload.caregiverEmail.lower().strip()).first()
    if not cg:
        raise HTTPException(
            status_code=404,
            detail=f"No caregiver account found with email '{payload.caregiverEmail}'. "
                   "Please ask your caregiver to register first."
        )

    # Prevent duplicate pending requests
    existing = db.query(LinkRequest).filter(
        LinkRequest.patientId   == payload.patientId,
        LinkRequest.caregiverId == cg.caregiverId,
        LinkRequest.status      == "pending",
    ).first()
    if existing:
        raise HTTPException(
            status_code=409,
            detail="You already have a pending request to this caregiver. "
                   "Please wait for them to respond."
        )

    # If patient is already linked to this caregiver, no need for a new request
    if patient.caregiverId == cg.caregiverId:
        raise HTTPException(status_code=409, detail="You are already connected to this caregiver.")

    req = LinkRequest(
        patientId=payload.patientId,
        caregiverId=cg.caregiverId,
        status="pending",
        message=payload.message,
    )
    db.add(req)
    db.commit()
    db.refresh(req)
    return _req_to_out(req)


# ── PATIENT: check link status ────────────────────────────────────────────────

@router.get("/patient/{patient_id}", response_model=PatientLinkStatus)
def get_patient_link_status(patient_id: int, db: Session = Depends(get_db)):
    """
    Returns the patient's current caregiver link status.
    Also returns any pending outgoing request.
    """
    patient = db.query(Patient).filter(Patient.patientId == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found.")

    # Active caregiver link
    cg = None
    if patient.caregiverId:
        cg = db.query(Caregiver).filter(Caregiver.caregiverId == patient.caregiverId).first()

    # Most recent non-cancelled request
    pending = db.query(LinkRequest).filter(
        LinkRequest.patientId == patient_id,
        LinkRequest.status.in_(["pending", "approved", "rejected"]),
    ).order_by(LinkRequest.createdAt.desc()).first()

    return PatientLinkStatus(
        linked=patient.caregiverId is not None,
        caregiverId=patient.caregiverId,
        caregiverName=cg.name if cg else None,
        caregiverEmail=cg.email if cg else None,
        caregiverPhone=cg.phone if cg else None,
        caregiverRelation=cg.relation if cg else None,
        pendingRequestId=pending.requestId if pending else None,
        pendingStatus=pending.status if pending else None,
    )


# ── PATIENT: cancel pending request or unlink ─────────────────────────────────

@router.delete("/patient/{patient_id}")
def patient_unlink_or_cancel(patient_id: int, db: Session = Depends(get_db)):
    """
    - If the patient has a pending request, cancel it.
    - If the patient is linked to a caregiver, unlink them.
    """
    patient = db.query(Patient).filter(Patient.patientId == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found.")

    changed = False

    # Cancel pending requests
    pending = db.query(LinkRequest).filter(
        LinkRequest.patientId == patient_id,
        LinkRequest.status    == "pending",
    ).all()
    for req in pending:
        req.status      = "cancelled"
        req.respondedAt = datetime.utcnow()
        changed = True

    # Unlink active caregiver
    if patient.caregiverId:
        patient.caregiverId = None
        changed = True

    if changed:
        db.commit()

    return {"detail": "Unlinked / request cancelled successfully."}


# ── CAREGIVER: list pending requests ─────────────────────────────────────────

@router.get("/caregiver/{caregiver_id}/requests", response_model=List[LinkRequestOut])
def get_caregiver_requests(caregiver_id: int, db: Session = Depends(get_db)):
    """
    Returns all link requests for a caregiver, most recent first.
    Includes both pending and historical (approved/rejected).
    """
    cg = db.query(Caregiver).filter(Caregiver.caregiverId == caregiver_id).first()
    if not cg:
        raise HTTPException(status_code=404, detail="Caregiver not found.")

    reqs = (
        db.query(LinkRequest)
        .filter(LinkRequest.caregiverId == caregiver_id)
        .order_by(LinkRequest.createdAt.desc())
        .all()
    )
    return [_req_to_out(r) for r in reqs]


# ── CAREGIVER: approve or reject ──────────────────────────────────────────────

@router.patch("/requests/{request_id}/respond", response_model=LinkRequestOut)
def respond_to_request(request_id: int, payload: RespondRequest, db: Session = Depends(get_db)):
    """
    Caregiver approves or rejects a link request.
    On approval, the patient's caregiverId is updated automatically.
    """
    if payload.action not in ("approved", "rejected"):
        raise HTTPException(status_code=400, detail="action must be 'approved' or 'rejected'.")

    req = db.query(LinkRequest).filter(LinkRequest.requestId == request_id).first()
    if not req:
        raise HTTPException(status_code=404, detail="Request not found.")

    if req.status != "pending":
        raise HTTPException(
            status_code=409,
            detail=f"This request has already been {req.status}."
        )

    req.status      = payload.action
    req.respondedAt = datetime.utcnow()

    if payload.action == "approved":
        patient = db.query(Patient).filter(Patient.patientId == req.patientId).first()
        if patient:
            patient.caregiverId = req.caregiverId

    db.commit()
    db.refresh(req)
    return _req_to_out(req)


# ── PATIENT: send link request by Caregiver ID ───────────────────────────────

@router.post("/request-by-id", response_model=LinkRequestOut, status_code=201)
def send_link_request_by_id(payload: SendLinkRequestById, db: Session = Depends(get_db)):
    """
    Patient sends a connection request to a caregiver using the Caregiver ID.
    """
    patient = db.query(Patient).filter(Patient.patientId == payload.patientId).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found.")

    cg = db.query(Caregiver).filter(Caregiver.caregiverId == payload.caregiverId).first()
    if not cg:
        raise HTTPException(
            status_code=404,
            detail=f"No caregiver found with ID #{payload.caregiverId}. Please verify the ID."
        )

    if patient.caregiverId == cg.caregiverId:
        raise HTTPException(status_code=409, detail="You are already connected to this caregiver.")

    existing = db.query(LinkRequest).filter(
        LinkRequest.patientId   == payload.patientId,
        LinkRequest.caregiverId == cg.caregiverId,
        LinkRequest.status      == "pending"
    ).first()
    if existing:
        raise HTTPException(
            status_code=409,
            detail="A pending connection request already exists between you and this caregiver."
        )

    req = LinkRequest(
        patientId=payload.patientId,
        caregiverId=cg.caregiverId,
        status="pending",
        initiatedBy="patient",
        message=payload.message or f"Patient {patient.name} requested to connect with Caregiver #{cg.caregiverId}."
    )
    db.add(req)
    db.commit()
    db.refresh(req)
    return _req_to_out(req)


# ── CAREGIVER: send link request by Patient ID ───────────────────────────────

@router.post("/caregiver-request-by-id", response_model=LinkRequestOut, status_code=201)
def caregiver_send_link_request_by_id(payload: CaregiverSendLinkRequestById, db: Session = Depends(get_db)):
    """
    Caregiver sends a connection request to a patient using the Patient ID.
    """
    cg = db.query(Caregiver).filter(Caregiver.caregiverId == payload.caregiverId).first()
    if not cg:
        raise HTTPException(status_code=404, detail="Caregiver not found.")

    patient = db.query(Patient).filter(Patient.patientId == payload.patientId).first()
    if not patient:
        raise HTTPException(
            status_code=404,
            detail=f"No patient found with ID #{payload.patientId}. Please verify the ID."
        )

    if patient.caregiverId == cg.caregiverId:
        raise HTTPException(status_code=409, detail="This patient is already connected to your account.")

    existing = db.query(LinkRequest).filter(
        LinkRequest.patientId   == patient.patientId,
        LinkRequest.caregiverId == payload.caregiverId,
        LinkRequest.status      == "pending"
    ).first()
    if existing:
        raise HTTPException(
            status_code=409,
            detail="A pending connection request already exists for this patient."
        )

    req = LinkRequest(
        patientId=patient.patientId,
        caregiverId=payload.caregiverId,
        status="pending",
        initiatedBy="caregiver",
        message=payload.message or f"Caregiver {cg.name} ({cg.relation or 'Family'}) requested to connect with you."
    )
    db.add(req)
    db.commit()
    db.refresh(req)
    return _req_to_out(req)


# ── PATIENT: view incoming requests from caregivers ──────────────────────────

@router.get("/patient/{patient_id}/incoming-requests", response_model=List[LinkRequestOut])
def get_patient_incoming_requests(patient_id: int, db: Session = Depends(get_db)):
    """
    Returns pending link requests sent by caregivers to this patient awaiting approval.
    """
    reqs = (
        db.query(LinkRequest)
        .filter(
            LinkRequest.patientId == patient_id,
            LinkRequest.initiatedBy == "caregiver",
            LinkRequest.status == "pending"
        )
        .order_by(LinkRequest.createdAt.desc())
        .all()
    )
    return [_req_to_out(r) for r in reqs]


# ── PATIENT: approve or reject request from caregiver ────────────────────────

@router.patch("/patient-requests/{request_id}/respond", response_model=LinkRequestOut)
def patient_respond_to_request(request_id: int, payload: RespondRequest, db: Session = Depends(get_db)):
    """
    Patient approves or rejects a connection request sent by a caregiver.
    """
    if payload.action not in ("approved", "rejected"):
        raise HTTPException(status_code=400, detail="action must be 'approved' or 'rejected'.")

    req = db.query(LinkRequest).filter(LinkRequest.requestId == request_id).first()
    if not req:
        raise HTTPException(status_code=404, detail="Request not found.")

    if req.status != "pending":
        raise HTTPException(status_code=409, detail=f"This request has already been {req.status}.")

    req.status      = payload.action
    req.respondedAt = datetime.utcnow()

    if payload.action == "approved":
        patient = db.query(Patient).filter(Patient.patientId == req.patientId).first()
        if patient:
            patient.caregiverId = req.caregiverId

    db.commit()
    db.refresh(req)
    return _req_to_out(req)

