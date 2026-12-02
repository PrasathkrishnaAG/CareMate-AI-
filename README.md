# CareMate-AI-
# CareMate AI – Adaptive Healthcare Assistant for Elderly Diabetes Patients

CareMate AI is an AI-powered healthcare assistant designed to support elderly individuals with Type 2 Diabetes through intelligent medication management, preventive care, and caregiver collaboration.

The platform combines adaptive medication reminders, deep learning-based diabetic foot ulcer screening, Generative AI-powered health guidance, and real-time caregiver monitoring into a unified healthcare application.

## Overview

Managing diabetes in elderly patients involves more than taking medication on time. Memory difficulties, complex medication schedules, limited mobility, and delayed detection of complications can make everyday healthcare challenging.

CareMate AI addresses these challenges through an integrated digital healthcare platform that adapts to individual patient routines, monitors medication adherence, assists with preliminary wound screening, and keeps caregivers informed about important health activities.

## Key Features

### 1. Adaptive Medication Management
- Personalized medication schedules based on prescribed regimens.
- Visual and audio medication reminders.
- One-tap medication confirmation.
- Medication adherence tracking and missed-dose monitoring.
- Adaptive reminder scheduling based on patient response patterns.

### 2. AI-Assisted Diabetic Foot Ulcer Screening
- Smartphone-based foot image capture and upload.
- Image quality validation and skin region isolation.
- Deep learning-based classification of normal skin and potentially abnormal ulcer images.
- Skin chrominance segmentation using RGB and YCbCr color spaces.
- Identification of relevant wound characteristics.
- Visual reference matching against a curated clinical image gallery.

### 3. Gemini-Powered Health Intelligence
- Personalized preventive healthcare guidance.
- AI-generated dietary and hydration suggestions.
- Context-aware foot-care recommendations.
- Health guidance informed by medication adherence and screening history.

### 4. Caregiver Monitoring
- Dedicated caregiver dashboard.
- Patient medication adherence monitoring.
- Missed-dose alerts and priority escalation.
- Patient-caregiver account linking.
- Emergency contact access.

### 5. Hydration and Appointment Management
- Daily water intake tracking.
- Personalized hydration goals.
- Doctor appointment scheduling.
- Appointment reminders and consultation tracking.

### 6. Diabetic Health Camp Locator
- Nearby diabetic health camp discovery.
- Distance calculation using the Haversine formula.
- Google Maps integration.
- Direct navigation to healthcare locations.

## System Architecture

CareMate AI follows a client-server architecture with separate frontend, backend, database, and AI processing components.

**Frontend:** React-based mobile-first application.

**Backend:** Python FastAPI REST API handling authentication, patient records, medication schedules, adherence tracking, caregiver operations, and application services.

**AI Processing:** PyTorch-based deep learning model for diabetic foot ulcer screening and Google Gemini integration for contextual health guidance.

**Database:** SQLite with SQLAlchemy ORM for structured data persistence.

## Technology Stack

| Category | Technologies |
|---|---|
| Frontend | React 19, TypeScript, Tailwind CSS |
| Backend | Python, FastAPI |
| Database | SQLite, SQLAlchemy |
| Deep Learning | PyTorch, CNN |
| Generative AI | Google Gemini 1.5 Flash |
| Computer Vision | Image Processing, RGB, YCbCr |
| Authentication | JWT-based Authentication |
| Maps | Google Maps Integration |
| Browser APIs | Web Speech API, Web Audio API |
| Development | Git, VS Code |

## Deep Learning Model – RobustDeepCNN

CareMate AI implements a custom four-block residual-style Convolutional Neural Network (CNN), named **RobustDeepCNN**, for preliminary diabetic foot ulcer screening.

The image processing pipeline combines:

- Image quality validation.
- Skin Region-of-Interest (ROI) extraction.
- RGB and YCbCr chrominance segmentation.
- Physiological wound biomarker analysis.
- CNN-based image classification.

### Model Evaluation

| Metric | Result |
|---|---:|
| Evaluation Images | 259 |
| Classification Accuracy | 96.14% |
| Inference Time | 19 ms |

The project also includes a comparative evaluation against Vision Transformer (ViT), VGG19, ResNet50, and MobileNetV2.

*Note: These results represent project-level experimental evaluation and do not establish clinical diagnostic accuracy. Clinical validation is required before real-world medical use.*

## Adaptive Medication Adherence Engine

Unlike conventional medication reminder applications that rely on fixed notification schedules, CareMate AI analyzes patient medication response patterns.

The system tracks:

- Scheduled medication time.
- Actual confirmation time.
- Medication response latency.
- Average adherence delay.
- Consecutive missed-dose patterns.

An Exponential Moving Average (EMA)-based approach helps identify recurring medication delays and supports adaptive reminder schedule suggestions based on observed patient routines.

## Project Highlights

- Integrated AI-powered healthcare platform.
- Custom deep learning architecture for preliminary wound screening.
- Behavioral analytics for adaptive medication reminders.
- Full-stack development using React and FastAPI.
- REST API-based backend architecture.
- Patient and caregiver collaboration.
- Accessibility-focused interface for elderly users.
- Integration of Generative AI and computer vision.

## Project Structure

The application is organized around the following major components:

- Frontend – Patient and caregiver interfaces.
- Backend – REST APIs and application logic.
- Database – Patient, medication, adherence, and appointment records.
- AI Models – Deep learning model and image processing pipeline.
- AI Integration – Gemini-powered health intelligence.
- Navigation – Health camp location and Google Maps integration.

## Future Enhancements

- Continuous Glucose Monitoring (CGM) integration.
- Smart wearable and IoT device connectivity.
- Advanced patient health analytics.
- Expanded clinical image datasets.
- Further model optimization and clinical validation.
- Enhanced caregiver notification mechanisms.

## Medical Disclaimer

CareMate AI is an academic software development project intended to support preventive healthcare and medication adherence.

The AI-powered wound screening module provides preliminary image-based assessments and is not a substitute for professional medical diagnosis. Medication decisions and treatment plans must always be guided by qualified healthcare professionals.

## Author

**Prasath Krishna AG**

Integrated M.Tech – Software Engineering  
Vellore Institute of Technology (VIT), Vellore

## License

This project is currently published for academic and educational purposes. A formal open-source license can be added separately.
