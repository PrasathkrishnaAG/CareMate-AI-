"""
CareMate AI — Chapter 3: Technical Specification
Detailed, academic, and technically complete specifications.
"""

from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from .styles import (
    add_chapter_heading, add_h2, add_h3, add_body_p, add_first_p,
    add_bullet_point, add_table_caption, format_p, set_cell_background,
    set_cell_margins, set_table_borders
)

def build_chapter_3(doc):
    add_chapter_heading(doc, 3, "Technical Specification")

    add_first_p(
        doc,
        "The technical specification defines the concrete computational hardware, software toolchains, operating systems, networking protocols, "
        "and architectural abstractions that underpin the CareMate AI preventive healthcare assistant. Developing an enterprise-grade "
        "medical AI assistant capable of performing real-time deep learning inference, transactional adherence state persistence, and cross-platform "
        "mobile presentation requires careful selection and orchestration of modern, efficient technologies. This chapter details the minimum "
        "and recommended hardware prerequisites, the software stack, system runtime environments, layered architecture, comparative technology "
        "rationale, and formal input-output contracts."
    )

    add_h2(doc, "3.1 Hardware Requirements")
    add_first_p(
        doc,
        "CareMate AI is developed and deployed across two primary computational domains: (1) the development and backend server environment, "
        "which executes the FastAPI microservice and performs PyTorch deep learning inference; and (2) the client endpoint environment, which "
        "encompasses physical mobile devices (smartphones and tablets) utilized by elderly patients and family caregivers."
    )
    add_body_p(
        doc,
        "During model development, training the custom 4-block RobustDeepCNN architecture requires sufficient memory and tensor acceleration "
        "to process batches of high-resolution dermal photographs without thermal throttling. On Apple Silicon architectures, PyTorch leverages "
        "Metal Performance Shaders (MPS) for hardware-accelerated matrix multiplication, significantly reducing training epoch durations. "
        "On the mobile client side, the application is engineered to operate efficiently on standard consumer smartphones equipped with optical "
        "cameras, requiring no specialized hardware sensors or wearable biometric peripherals."
    )

    add_table_caption(doc, "3.1", "Hardware Requirements and Workstation Specifications")

    hw_data = [
        ("1", "Host Workstation Processor", "Apple Silicon M-Series (M1/M2/M3) or Intel Core i7 10th Gen+ (8 Cores, 16 Threads)", "Executes backend microservices, PyTorch tensor training, and static analysis pipelines."),
        ("2", "System Memory (RAM)", "16 GB Unified Memory (Recommended: 32 GB for concurrent model training)", "Maintains in-memory dataset tensors, database pools, and development servers simultaneously."),
        ("3", "Persistent Storage", "512 GB PCIe NVMe Solid State Drive (SSD)", "Provides high IOPS for rapid dataset loading, SQLite transactions, and model weight checkpointing."),
        ("4", "GPU / Tensor Accelerator", "Apple Metal Performance Shaders (MPS) or NVIDIA RTX 3060+ (6 GB VRAM)", "Accelerates 4-block deep CNN training, gradient descent, and real-world image inference."),
        ("5", "Client Test Devices", "Apple iPhone (iOS 17+) and Android Smartphones (Android 11+, e.g. Samsung/Pixel)", "Validates mobile touch accessibility, viewport scaling, camera capture, and Web Audio APIs."),
        ("6", "Camera Sensor", "Standard 12 MP+ Smartphone Camera with autofocus and LED flash", "Captures clinical dermal wound images for ROI chrominance segmentation and ulcer screening."),
        ("7", "Display & Peripherals", "Retina / Full HD Display (1920x1080 minimum), standard keyboard & mouse", "Enables concurrent side-by-side inspection of client dashboards, terminal logs, and model graphs."),
    ]

    t_hw = doc.add_table(rows=len(hw_data) + 1, cols=4)
    t_hw.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_hw, "D3D3D3")

    hdr_hw = t_hw.rows[0]
    set_cell_background(hdr_hw.cells[0], "003366")
    set_cell_background(hdr_hw.cells[1], "003366")
    set_cell_background(hdr_hw.cells[2], "003366")
    set_cell_background(hdr_hw.cells[3], "003366")
    hdr_hw.cells[0].width = Inches(0.6)
    hdr_hw.cells[1].width = Inches(1.8)
    hdr_hw.cells[2].width = Inches(2.2)
    hdr_hw.cells[3].width = Inches(1.9)
    for i, title in enumerate(["S.No", "Component", "Minimum / Recommended Specification", "Architectural Purpose"]):
        p = hdr_hw.cells[i].paragraphs[0]
        p.add_run(title).bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)

    for idx, (sno, comp, spec, purp) in enumerate(hw_data, start=1):
        row = t_hw.rows[idx]
        if idx % 2 == 1:
            for cell in row.cells:
                set_cell_background(cell, "F8FAFC")
        for cell in row.cells:
            set_cell_margins(cell, 60, 60, 80, 80)
        row.cells[0].width = Inches(0.6)
        row.cells[1].width = Inches(1.8)
        row.cells[2].width = Inches(2.2)
        row.cells[3].width = Inches(1.9)
        for i, val in enumerate([sno, comp, spec, purp]):
            p = row.cells[i].paragraphs[0]
            format_p(p, 1, 1, 1.15)
            r = p.add_run(val)
            if i in [0, 1]:
                r.bold = True

    add_h2(doc, "3.2 Software Requirements")
    add_first_p(
        doc,
        "The software architecture is engineered using modern, open-source programming frameworks that maximize runtime execution speed, "
        "developer velocity, type safety, and maintainability. The technology stack decouples the heavy computational backend from the "
        "lightweight client presentation layer via standard RESTful APIs and JSON schemas."
    )

    add_table_caption(doc, "3.2", "Software Requirements and Development Dependencies")

    sw_data = [
        ("1", "Operating System", "macOS Sonoma / Sequoia (Unix-based development host)", "Primary development, containerization, and native iOS toolchain execution."),
        ("2", "Backend Runtime", "Python 3.11.x / 3.13.x", "Core backend language providing native asynchronous coroutine execution and ML bindings."),
        ("3", "Web Framework", "FastAPI (v0.115+)", "High-performance asynchronous REST API framework powered by Starlette and Pydantic validation."),
        ("4", "ASGI Server", "Uvicorn (v0.32+)", "Lightning-fast ASGI web server implementation based on uvloop and httptools."),
        ("5", "Deep Learning Framework", "PyTorch (v2.5+) and Torchvision (v0.20+)", "Powers the custom 4-block RobustDeepCNN model training, tensor transformations, and inference."),
        ("6", "Computer Vision Libraries", "OpenCV (cv2 v4.10+), Pillow (PIL v10.4+), NumPy", "Executes skin chrominance segmentation, color space conversions, and biomarker area extraction."),
        ("7", "Database & ORM", "SQLite 3 with SQLAlchemy (v2.0+) ORM", "Provides relational, ACID-compliant transactional persistence for patient adherence records."),
        ("8", "Generative AI SDK", "Google GenAI Python SDK (Gemini 1.5 Flash)", "Synthesizes multimodal patient history into natural-language daily guidance and care advice."),
        ("9", "Frontend Framework", "React 19 with TypeScript (~5.7.2)", "Builds senior-accessible, component-driven single-page user interfaces with strict compile-time types."),
        ("10", "Frontend Bundler", "Vite (v6.1.0+)", "Ultra-fast ESM-based frontend tooling providing instant hot module replacement (HMR) and optimized builds."),
        ("11", "Styling Engine", "Tailwind CSS (v3.4.17) with PostCSS and Autoprefixer", "Delivers utility-first, responsive, and high-contrast CSS styling tailored for geriatric visual clarity."),
        ("12", "Iconography", "Lucide React (v0.475+)", "Provides lightweight, semantically clear SVG icons representing medical entities and actions."),
        ("13", "Audio Synthesizer", "Web Audio API & Web Speech Synthesis API", "Emits gentle synthesizer chime reminders and speaks daily guidance aloud for visually impaired seniors."),
        ("14", "Mapping & Navigation", "Google Maps Universal Intent API & Google Maps Embed", "Generates turn-by-turn walking and driving navigation routes to regional health camps."),
    ]

    t_sw = doc.add_table(rows=len(sw_data) + 1, cols=4)
    t_sw.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_sw, "D3D3D3")

    hdr_sw = t_sw.rows[0]
    set_cell_background(hdr_sw.cells[0], "003366")
    set_cell_background(hdr_sw.cells[1], "003366")
    set_cell_background(hdr_sw.cells[2], "003366")
    set_cell_background(hdr_sw.cells[3], "003366")
    hdr_sw.cells[0].width = Inches(0.6)
    hdr_sw.cells[1].width = Inches(1.8)
    hdr_sw.cells[2].width = Inches(2.2)
    hdr_sw.cells[3].width = Inches(1.9)
    for i, title in enumerate(["S.No", "Software Component", "Version / Specification", "Architectural Role"]):
        p = hdr_sw.cells[i].paragraphs[0]
        p.add_run(title).bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)

    for idx, (sno, comp, spec, purp) in enumerate(sw_data, start=1):
        row = t_sw.rows[idx]
        if idx % 2 == 1:
            for cell in row.cells:
                set_cell_background(cell, "F8FAFC")
        for cell in row.cells:
            set_cell_margins(cell, 60, 60, 80, 80)
        row.cells[0].width = Inches(0.6)
        row.cells[1].width = Inches(1.8)
        row.cells[2].width = Inches(2.2)
        row.cells[3].width = Inches(1.9)
        for i, val in enumerate([sno, comp, spec, purp]):
            p = row.cells[i].paragraphs[0]
            format_p(p, 1, 1, 1.15)
            r = p.add_run(val)
            if i in [0, 1]:
                r.bold = True

    add_h2(doc, "3.3 System Requirements")
    add_first_p(
        doc,
        "System requirements define the operational dependencies, network environments, and security configurations required to run CareMate AI "
        "reliably across development, testing, and production phases."
    )
    add_body_p(
        doc,
        "1. Network Configuration: The backend FastAPI microservice binds to `0.0.0.0:8000`, enabling accessibility across local Wi-Fi networks "
        "and mobile hotspots. The Vite development frontend binds to `0.0.0.0:5173` with reverse proxy forwarding configured for all `/api` "
        "and `/uploads` routes. This architecture permits mobile devices connected to the same local area network (LAN) to test the application "
        "seamlessly via standard mobile web browsers without cross-origin resource sharing (CORS) blockades."
    )
    add_body_p(
        doc,
        "2. Geolocation & Camera Permissions: The client device must support W3C Geolocation APIs (`navigator.geolocation`) and HTML5 Media Capture "
        "APIs (`<input type='file' accept='image/*' capture='environment'>`). The browser or mobile wrapper must grant explicit user permission "
        "for camera and location access."
    )
    add_body_p(
        doc,
        "3. Security & Sandboxing: All communications must be transport-encrypted using TLS 1.3 in production environments. Passwords are hashed "
        "using salted bcrypt algorithms before storage. Uploaded medical photographs are stored in isolated server directories with unique UUIDs "
        "to prevent directory traversal and unauthorized enumeration."
    )

    add_h2(doc, "3.4 Hardware and Software Architecture")
    add_first_p(
        doc,
        "CareMate AI is organized into a modular, multi-tier software architecture comprising five decoupled architectural layers:"
    )

    layers = [
        ("Layer 1: Client Presentation Layer (Frontend)", "Implemented in React 19, TypeScript, and Tailwind CSS. Renders senior-accessible views: Patient Home, Active Dose Reminders, AI Wound Screening, Doctor Appointments, Caregiver Dashboard, and Health Camp Finder. Taps native browser APIs for speech synthesis, audio chimes, camera access, and geolocation."),
        ("Layer 2: Network & Proxy Layer", "Managed by Vite dev server proxies in development and reverse-proxy web servers (Nginx/Cloudflare) in production. Routes incoming REST HTTP requests, terminates SSL, and resolves static asset caching."),
        ("Layer 3: Application & Business Logic Layer (FastAPI)", "Asynchronous Python microservice containing modular routers: `/auth`, `/medications`, `/adherence`, `/wound`, `/adaptive`, `/appointments`, `/caregiver`, and `/health-camps`. Enforces Pydantic schema validation and business logic rules."),
        ("Layer 4: Deep Learning & Computer Vision Inference Layer", "Houses the PyTorch deep learning models (RobustDeepCNN, ViT, VGG19, ResNet50, MobileNetV2), the Dermal Chrominance Skin ROI Isolator, the Granulation/Necrosis Biomarker Quantifier, and the Google Gemini 1.5 Flash multimodal reasoning connector."),
        ("Layer 5: Data Persistence & File Storage Layer", "Consists of an ACID-compliant relational database (`caremate.db` via SQLAlchemy ORM) maintaining 14 tables, alongside server-side file directories (`/uploads`) storing timestamped dermal photographs."),
    ]

    for l_title, l_desc in layers:
        add_bullet_point(doc, l_title, l_desc)

    add_h2(doc, "3.5 Technology Stack")
    add_first_p(
        doc,
        "Selecting the appropriate technology stack was a deliberate engineering decision aimed at balancing high inference throughput, "
        "senior accessibility, rapid mobile iteration, and zero-cost cloud deployment. Table 3.3 summarizes the technological alternatives "
        "evaluated and the architectural rationale for each selected tool."
    )

    add_table_caption(doc, "3.3", "Technology Stack Comparison and Architectural Roles")

    stack_data = [
        ("Client Framework", "React 19 + TypeScript", "Native Android Java/Kotlin, Flutter", "React 19 provides universal cross-platform reach across iOS, Android, and desktop clinic browsers from a single codebase, drastically reducing dual-platform maintenance overhead."),
        ("Styling & UX", "Tailwind CSS", "Bootstrap, Material-UI", "Tailwind offers utility-first, rapid micro-adjustments for senior accessibility (high-contrast ratios, large touch targets, responsive viewport clamps) without CSS bloat."),
        ("Backend Server", "FastAPI (Python)", "Django, Flask, Node.js Express", "FastAPI delivers native asynchronous IO, automatic OpenAPI/Swagger documentation, and native Python interoperability with PyTorch and OpenCV pipelines."),
        ("Deep Learning Framework", "PyTorch", "TensorFlow / Keras, ONNX", "PyTorch provides dynamic computation graphs, seamless Apple Silicon MPS acceleration, and clean custom residual CNN class subclassing."),
        ("Image Preprocessing", "OpenCV + PIL", "ImageMagick, SciPy", "OpenCV enables highly optimized NumPy array vectorization for RGB and YCbCr dermal chrominance thresholding."),
        ("Persistence Engine", "SQLite + SQLAlchemy ORM", "MongoDB, PostgreSQL, MySQL", "SQLite provides zero-configuration, lightweight, serverless relational persistence ideal for local clinical edge deployments, with clean SQLAlchemy ORM models."),
        ("Generative AI Engine", "Google Gemini 1.5 Flash", "OpenAI GPT-4o, Local Llama 3", "Gemini 1.5 Flash features low token latency, strong clinical reasoning, structured JSON response adherence, and generous free-tier API quotas."),
        ("Maps & Routing", "Google Maps Universal Intent", "Mapbox SDK, Google Maps JS SDK", "Universal Intent URLs require zero paid API keys, eliminate billing risks, and deep-link directly into native mobile Google Maps apps on smartphones."),
    ]

    t_stack = doc.add_table(rows=len(stack_data) + 1, cols=4)
    t_stack.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_stack, "D3D3D3")

    hdr_st = t_stack.rows[0]
    set_cell_background(hdr_st.cells[0], "003366")
    set_cell_background(hdr_st.cells[1], "003366")
    set_cell_background(hdr_st.cells[2], "003366")
    set_cell_background(hdr_st.cells[3], "003366")
    hdr_st.cells[0].width = Inches(1.3)
    hdr_st.cells[1].width = Inches(1.6)
    hdr_st.cells[2].width = Inches(1.6)
    hdr_st.cells[3].width = Inches(2.0)
    for i, title in enumerate(["Functional Tier", "Selected Technology", "Evaluated Alternatives", "Architectural Rationale"]):
        p = hdr_st.cells[i].paragraphs[0]
        p.add_run(title).bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)

    for idx, (tier, sel, alt, rat) in enumerate(stack_data, start=1):
        row = t_stack.rows[idx]
        if idx % 2 == 1:
            for cell in row.cells:
                set_cell_background(cell, "F8FAFC")
        for cell in row.cells:
            set_cell_margins(cell, 60, 60, 80, 80)
        row.cells[0].width = Inches(1.3)
        row.cells[1].width = Inches(1.6)
        row.cells[2].width = Inches(1.6)
        row.cells[3].width = Inches(2.0)
        for i, val in enumerate([tier, sel, alt, rat]):
            p = row.cells[i].paragraphs[0]
            format_p(p, 1, 1, 1.15)
            r = p.add_run(val)
            if i in [0, 1]:
                r.bold = True

    add_h2(doc, "3.6 Input and Output Specification")
    add_first_p(
        doc,
        "CareMate AI operates on structured, strictly validated input and output data contracts across all sub-systems. Table 3.4 outlines "
        "the principal input-output interfaces."
    )

    add_table_caption(doc, "3.4", "Input and Output Data Structures Specification")

    io_data = [
        ("Dose Confirmation Log", "POST /api/v1/adherence/log\nJSON: {patientId, medicationId, response, latencyMinutes}", "JSON: {recordId, patientId, medicationId, timestamp, response, notes}\nHTTP 200 OK", "Records dose confirmation ('Taken', 'Delayed', 'Missed') and updates patient compliance statistics."),
        ("DFU Image Screening", "POST /api/v1/wound/screen\nMultipart Form: file (JPEG/PNG image), patientId, notes", "JSON: {screeningId, predictedClass, confidence, urgencyLevel, craterPct, necrPct, topMatches, advice}\nHTTP 200 OK", "Processes dermal photograph through skin ROI segmentation and deep CNN, returning ulcer classification and reference matches."),
        ("Daily Guidance Generation", "GET /api/v1/adaptive/patient/{id}/daily-guidance\nURL Path Parameter: patientId", "JSON: {date, healthScore, overallStatus, dailyTip, dietSuggestion, footCareTip, daySubtitle}\nHTTP 200 OK", "Synthesizes multi-source patient data into date-specific, time-of-day tailored preventive health advice."),
        ("Health Camps Proximity", "GET /api/v1/health-camps?lat=12.97&lon=79.15\nQuery Params: Optional patient GPS", "JSON: List[{campId, name, location, dateRange, distanceKm, directionsUrl, upcomingBadge}]\nHTTP 200 OK", "Returns sorted list of nearby diabetic health camps with auto-rolled future dates and Google Maps routing URLs."),
        ("Appointment Scheduling", "POST /api/v1/appointments/\nJSON: {patientId, doctorName, specialty, dateTime, purpose}", "JSON: {appointmentId, patientId, doctorName, specialty, dateTime, purpose, status}\nHTTP 200 OK", "Persists clinical consultation details in database and schedules Web Audio reminder chimes."),
        ("Caregiver Escalation", "GET /api/v1/caregiver/{id}/alerts\nURL Path Parameter: caregiverId", "JSON: List[{alertId, patientName, alertType, severity, message, timestamp, acknowledged}]\nHTTP 200 OK", "Retrieves high-priority non-adherence and abnormal ulcer alerts for caregiver intervention."),
    ]

    t_io = doc.add_table(rows=len(io_data) + 1, cols=4)
    t_io.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_io, "D3D3D3")

    hdr_io = t_io.rows[0]
    set_cell_background(hdr_io.cells[0], "003366")
    set_cell_background(hdr_io.cells[1], "003366")
    set_cell_background(hdr_io.cells[2], "003366")
    set_cell_background(hdr_io.cells[3], "003366")
    hdr_io.cells[0].width = Inches(1.3)
    hdr_io.cells[1].width = Inches(1.8)
    hdr_io.cells[2].width = Inches(1.8)
    hdr_io.cells[3].width = Inches(1.6)
    for i, title in enumerate(["Functional Module", "Input Specification & Protocol", "Output Specification & Format", "Clinical & System Purpose"]):
        p = hdr_io.cells[i].paragraphs[0]
        p.add_run(title).bold = True
        p.runs[0].font.color.rgb = RGBColor(255, 255, 255)

    for idx, (fmod, inp, outp, purp) in enumerate(io_data, start=1):
        row = t_io.rows[idx]
        if idx % 2 == 1:
            for cell in row.cells:
                set_cell_background(cell, "F8FAFC")
        for cell in row.cells:
            set_cell_margins(cell, 60, 60, 80, 80)
        row.cells[0].width = Inches(1.3)
        row.cells[1].width = Inches(1.8)
        row.cells[2].width = Inches(1.8)
        row.cells[3].width = Inches(1.6)
        for i, val in enumerate([fmod, inp, outp, purp]):
            p = row.cells[i].paragraphs[0]
            format_p(p, 1, 1, 1.15)
            r = p.add_run(val)
            if i == 0:
                r.bold = True

print("Chapter 3 module created successfully.")
