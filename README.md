<p align="center">
  <img src="docs/assets/hero-banner.svg" alt="Persevex Offer Letter &amp; Certificate Generator Banner" width="100%" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Organization-Persevex%20LLP-003366?style=for-the-badge" alt="Organization" />
  <img src="https://img.shields.io/badge/Python-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12+" />
  <img src="https://img.shields.io/badge/Framework-Flask%203.1.3-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask" />
  <img src="https://img.shields.io/badge/Database-Supabase%20%7C%20SQLite-3FCF8E?style=for-the-badge&logo=supabase&logoColor=white" alt="Supabase / SQLite" />
  <img src="https://img.shields.io/badge/Hosting-Vercel%20Serverless-000000?style=for-the-badge&logo=vercel&logoColor=white" alt="Vercel" />
  <img src="https://img.shields.io/badge/Tests-252%20passed%2C%2016%20subtests-brightgreen?style=for-the-badge&logo=pytest&logoColor=white" alt="Tests" />
</p>

<p align="center">
  <strong>An enterprise-grade document automation and verification platform engineered for Persevex LLP. Generates official internship offer letters, campus ambassador appointments, and completion credentials with pixel-perfect PDF rendering, scannable QR verification, spreadsheet bulk processing, and automated email dispatch.</strong>
</p>

---

## Table of Contents

- [Platform Overview](#platform-overview)
- [Workflow Infographic](#workflow-infographic)
- [Application Screenshots](#application-screenshots)
- [Six Core Document Workflows](#six-core-document-workflows)
- [Feature Highlights](#feature-highlights)
  - [1. Offer Letter Pipeline](#1-offer-letter-pipeline)
  - [2. Flexible Stipend Configuration](#2-flexible-stipend-configuration)
  - [3. High-Performance Bulk Processing](#3-high-performance-bulk-processing)
  - [4. Public QR Certificate Verification](#4-public-qr-certificate-verification)
  - [5. Automated Email Delivery &amp; IMAP Sync](#5-automated-email-delivery-imap-sync)
  - [6. Unified History &amp; Audit Dashboard](#6-unified-history-audit-dashboard)
- [System Architecture](#system-architecture)
- [Document Generation Lifecycle](#document-generation-lifecycle)
- [Technology Stack](#technology-stack)
- [Project Directory Structure](#project-directory-structure)
- [Installation &amp; Local Setup](#installation-local-setup)
- [Environment Configuration](#environment-configuration)
- [Usage Instructions](#usage-instructions)
- [Automated Testing &amp; Quality](#automated-testing-quality)
- [Deployment Architecture](#deployment-architecture)
- [Security &amp; Data Protection](#security-data-protection)
- [Troubleshooting &amp; FAQ](#troubleshooting-faq)
- [Contributing](#contributing)
- [License](#license)

---

## Platform Overview

The **Persevex Offer Letter & Certificate Generator** is a production administrative web application developed for **Persevex LLP** (an MSME-registered and Startup India-recognized organization).

Managing large-scale intern cohorts and campus ambassador programs manually creates severe bottlenecks: generating individual PDFs, emailing each recipient, preventing accidental duplicates, and verifying credentials after completion. This platform provides an end-to-end automated solution:

<p align="center">
  <img src="docs/assets/platform-overview.svg" alt="Persevex Platform Overview" width="95%" />
</p>

1. **High-Precision PDF Overlay**: Utilizes the PyMuPDF (`fitz`) engine to render dynamic student information, dates, stipend structures, and calculated schedules directly onto master templates.
2. **Real-Time Client Preview**: Renders instant, interactive PDF previews in-browser before any administrative delivery or download decision.
3. **Automated Secure Delivery**: Coordinates SMTP/SSL document delivery with recipient formatting and IMAP Sent-folder synchronization.
4. **Resilient Data Persistence**: Operates a primary cloud connection to Supabase (PostgreSQL) paired with a transparent, zero-config local SQLite fallback.
5. **Tamper-Evident QR Verification**: Stamps cryptographically randomized identifiers (`PXL-CERT-YYYY-XXXXXX`) onto every certificate, resolving to a public verification portal.
6. **Cooperative Bulk Job Manager**: Parses `.xlsx`, `.xls`, and `.csv` files, isolates malformed rows, flags duplicate submissions, and supports graceful cancellation.

---

## Workflow Infographic

The journey from candidate data entry to authenticated document delivery and employer QR validation:

<p align="center">
  <img src="docs/assets/workflow-infographic.svg" alt="Persevex End-to-End Workflow Infographic" width="100%" />
</p>

<p align="center">
  <img src="docs/screenshots/persevex-app-workflow.gif" alt="Persevex Platform Interactive Workflow Animation" width="90%" />
</p>

---

## Application Screenshots

Authentic interface views from the active Persevex administrative system:

### 1. Internship Offer Letter Generator

Generates customized appointment letters with configurable duration (2–6 months), stipend tiers, automatic hour computations, and side-by-side live PDF preview.

<p align="center">
  <img src="docs/screenshots/offer-letter.png" alt="Internship Offer Letter Generator" width="90%" />
</p>

---

### 2. Campus Ambassador Offer Letter Generator

Administers official 2-page Campus Ambassador appointments with candidate details and appointment dates.

<p align="center">
  <img src="docs/screenshots/ca-offer-letter.png" alt="Campus Ambassador Offer Letter Generator" width="90%" />
</p>

---

### 3. Internship Completion Certificate Generator

Awards verified completion certificates with dynamic domain tracks, dates, and embedded QR verification codes.

<p align="center">
  <img src="docs/screenshots/internship-certificate.png" alt="Internship Completion Certificate Generator" width="90%" />
</p>

---

### 4. Campus Ambassador Certificate Generator

Produces official ambassador recognition certificates with precise typographic alignment and program dates.

<p align="center">
  <img src="docs/screenshots/ca-certificate.png" alt="Campus Ambassador Certificate Generator" width="90%" />
</p>

---

### 5. Course Completion Certificate Generator

Generates verified course completion credentials featuring dynamic student name fitting, auto-wrapped course descriptions, and QR authenticity links.

<p align="center">
  <img src="docs/screenshots/course-certificate.png" alt="Course Completion Certificate Generator" width="90%" />
</p>

---

### 6. Administrator Authentication Portal

Clean administrative authentication interface enforcing session security and timing-attack resistant credential verification.

<p align="center">
  <img src="docs/screenshots/admin-login.png" alt="Administrator Authentication Portal" width="90%" />
</p>

---


## Six Core Document Workflows

The platform provides complete issuance, preview, download, and email delivery for six distinct document categories:

| # | Document Workflow | Master Template File | Page Layout | Supported Modes | Key Specifications |
|---|---|---|---|---|---|
| **1** | **Internship Offer Letter (With Hours)** | `pdf_templates/with_hours.pdf` | A4 Portrait | Single & Bulk | Searchable domain selection (23+ tracks or custom), 2–6 month duration, weekly hours breakdown, stipend selection |
| **2** | **Internship Offer Letter (Without Hours)** | `pdf_templates/without_hours.pdf` | A4 Portrait | Single & Bulk | Appointment letter without weekly hours schedule, custom duration, flexible stipend options |
| **3** | **Campus Ambassador Offer Letter** | `pdf_templates/campus_ambassador_template.pdf` | 2-Page A4 | Single & Bulk | Two-page appointment letter with candidate name and appointment date |
| **4** | **Internship Completion Certificate** | `pdf_templates/certificate_clean_bg.png` | A4 Landscape | Single & Bulk | Dynamic typography, issue date, unique Certificate ID, and scannable QR verification code |
| **5** | **Course Completion Certificate** | `pdf_templates/Course Completion Certificate.pdf` | Custom A4 | Single & Bulk | Multi-line auto-wrapped course title, student name fitting, and embedded QR code |
| **6** | **Campus Ambassador Certificate** | `pdf_templates/campus_ambassador_certificate.pdf` | A4 Landscape | Single & Bulk | Font extraction, transparent glyph redactions, and program tenure |

---

## Feature Highlights


### 1. Offer Letter Pipeline

<p align="center">
  <img src="docs/assets/offer-letter-pipeline.svg" alt="Offer Letter Generation Pipeline" width="90%" />
</p>

- **Precision Text Overlay**: Ingests master templates and overlays OpenSans typography with sub-millimeter baseline alignment.
- **Dynamic Field Auto-Calculation**: Computes duration in weeks and calculates total internship hours automatically.
- **Searchable Domain Select**: Choose from 23+ predefined technical tracks (e.g., Full Stack Web Development, AI/ML, Data Science, Cyber Security, UI/UX Design) or type any custom domain.

---

### 2. Flexible Stipend Configuration

The offer letter generator provides a dedicated stipend configuration selector:

- **None**: Completely suppresses stipend clauses for academic or non-stipendiary tracks.
- **Preset Tiers**: Instant selection formatted consistently on official documents:
  - `10k` — Formatted as `₹10,000/- per month`
  - `12k` — Formatted as `₹12,000/- per month`
  - `15k` — Formatted as `₹15,000/- per month`
  - `18k` — Formatted as `₹18,000/- per month`
- **Custom Stipend**: Supports any custom numerical amount with clean currency sanitization.


---

### 3. High-Performance Bulk Processing

<p align="center">
  <img src="docs/assets/bulk-processing-engine.svg" alt="Bulk Processing Engine" width="90%" />
</p>

<p align="center">
  <img src="docs/assets/bulk-workflow-animation.gif" alt="Bulk Spreadsheet Processing Animation" width="90%" />
</p>

- **Multi-Format Spreadsheet Ingestion**: Ingests `.xlsx`, `.xls`, and `.csv` files using `openpyxl` and `xlrd` with case-insensitive column header mapping.
- **Pre-Flight Row Isolation**: Validates each row individually; corrupt or incomplete records are quarantined with clear feedback while valid candidates proceed.
- **Duplicate Prevention**: Cross-checks candidate email and domain against existing database history before dispatching.
- **Targeted Sending**:
  - `Send New Mails Only`: Dispatches exclusively to candidates without prior delivery records.
  - `Send All Mails`: Explicitly re-dispatches to every valid candidate in the spreadsheet.
- **Cooperative Cancellation**: `BulkJobManager` monitors execution flags, enabling administrators to cancel running jobs safely without state corruption.

---

### 4. Public QR Certificate Verification

<p align="center">
  <img src="docs/assets/certificate-verification.svg" alt="Certificate Verification Lifecycle" width="90%" />
</p>

<p align="center">
  <img src="docs/assets/qr-verification-animation.gif" alt="Certificate QR Scan Animation" width="90%" />
</p>

- **Cryptographic Identifiers**: Certificates receive unique identifiers (`PXL-CERT-YYYY-XXXXXX`) generated via cryptographic randomization.
- **Scannable QR Codes**: High-contrast QR codes link directly to `/verify/<certificate_id>`.
- **Public Verification View**: Anyone can scan the QR code to verify credential authenticity. Displays student name, domain, issue date, and an embedded PDF preview.
- **Verified Download**: Verifiers can download the authentic, tamper-evident PDF directly from the verification portal.
- **Administrative Revocation**: Allows administrators to revoke compromised credentials (`certificate_status = "revoked"`), instantly invalidating downloads with an HTTP 410 response.

---

### 5. Automated Email Delivery &amp; IMAP Sync

<p align="center">
  <img src="docs/assets/email-delivery-sync.svg" alt="Email Delivery and IMAP Synchronization" width="90%" />
</p>

- **Authenticated Transport**: Outbound messages are delivered over secure SMTP SSL (Port 465).
- **In-Memory Attachment**: Attaches the generated PDF directly from memory or ephemeral `/tmp` storage.
- **IMAP Sent Folder Synchronization**: Simultaneously appends sent messages to the administrator's IMAP Sent mailbox (Port 993) to preserve a reliable administrative audit trail.
- **Idempotency Safeguards**: Tracks delivery lifecycle (`PENDING` → `SENT` / `FAILED` / `UNCERTAIN`) and increments `send_count` upon confirmed dispatch.

---

### 6. Unified History &amp; Audit Dashboard

- **Consolidated Audit**: Access all historical records across offer letters, ambassador letters, and certificates from a single unified view at `/history`.
- **Real-Time Filtering**: Filter by document category, or search by candidate name, email, or certificate ID.
- **One-Click Export**: Export complete or filtered audit logs directly to Microsoft Excel (`.xlsx`) or `.csv`.
- **Record Management**: Supports individual and batch record deletion with safety confirmations.

---

## System Architecture

<p align="center">
  <img src="docs/assets/tech-architecture.svg" alt="Integrated Technology Architecture" width="90%" />
</p>

```mermaid
flowchart TD
    subgraph Client["🌐 Browser Client"]
        Admin["Administrator (Authenticated Session)"]
        PublicUser["Public Verifier (QR Scan)"]
    end

    subgraph Core["⚙️ Flask Application Core (app.py)"]
        Auth["Session Auth & Route Guards"]
        JobMgr["BulkJobManager (Async Coordinator)"]
        VerifyEndpoint["Public Verification Controller (/verify)"]
    end

    subgraph Services["📦 Service Layer"]
        CertSvc["Certificate Service (certificate_service.py)"]
        CourseSvc["Course Certificate Service (course_certificate_service.py)"]
        CASvc["Campus Ambassador Service (ca_certificate_service.py)"]
        BulkSvc["Bulk Offer & Certificate Services"]
    end

    subgraph Storage["💾 Persistence Layer (database/repository.py)"]
        Repo["Unified Data Repository"]
        Supa[(Primary: Supabase PostgreSQL)]
        Sqlite[(Fallback: SQLite3 Local DB)]
    end

    subgraph External["📬 External Systems & Output"]
        PyMuPDF["PyMuPDF Engine (Text & Font Overlay)"]
        QRGen["QR Code Generator (qrcode + PIL)"]
        SMTP["SMTP Server (Port 465 SSL/TLS)"]
        IMAP["IMAP Server (Sent Folder Sync)"]
    end

    Admin -->|"HTTP POST / GET"| Auth
    PublicUser -->|"Scan QR / GET"| VerifyEndpoint
    Auth --> JobMgr
    Auth --> Services
    JobMgr --> BulkSvc
    Services --> PyMuPDF
    Services --> QRGen
    Services --> SMTP
    SMTP --> IMAP
    Services --> Repo
    VerifyEndpoint --> Repo
    Repo -->|"Primary Connection"| Supa
    Repo -->|"Offline / Resilient Fallback"| Sqlite
```

---

## Document Generation Lifecycle

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrator
    participant UI as Browser Interface
    participant App as Flask Core (app.py)
    participant Engine as PyMuPDF Engine
    participant DB as Repository (Supabase/SQLite)
    participant SMTP as Outbound SMTP Server
    actor Candidate as Recipient Candidate

    Admin->>UI: Enter student details, track, dates & stipend
    UI->>App: POST /generate (JSON payload)
    App->>Engine: Stream template bytes & overlay typography
    Engine-->>App: Completed PDF bytes
    App-->>UI: Return preview URL / render in-browser
    Admin->>UI: Review document preview & click "Send Email"
    UI->>App: POST /send-email
    App->>SMTP: Dispatch message with attached PDF
    SMTP-->>App: 250 Delivery Confirmation
    App->>DB: Log delivery history (Status: SENT, send_count: 1)
    App-->>UI: Delivery confirmation notification
    SMTP->>Candidate: Candidate receives email with official PDF
```

---

## Technology Stack

| Layer | Technology | Version | Purpose in Application |
|---|---|---|---|
| **Runtime** | Python | 3.12+ | Core server execution runtime |
| **Web Framework** | Flask | 3.1.3 | HTTP routing, request dispatching, session cookies |
| **PDF Engine** | PyMuPDF (`fitz`) | 1.28.2 | Fast vector text overlay, embedded fonts, glyph redactions |
| **Cloud Database** | Supabase (`supabase-py`) | 2.31.0 | Primary PostgreSQL cloud persistence across deployments |
| **Local Database** | SQLite3 | Built-in | Automatic zero-configuration fallback for offline development |
| **Imaging & QR** | Pillow & `qrcode` | 10.0.0+ / 7.4.2+ | Dynamic QR generation, thumbnail rendering, image processing |
| **Spreadsheets** | `openpyxl` & `xlrd` | 3.1.2+ / 2.0.1+ | Parsing `.xlsx` and `.xls` files for bulk operations |
| **Email Transport** | `smtplib` & `imaplib` | Built-in | SSL/TLS email dispatch (Port 465) with Sent-folder sync |
| **Frontend UI** | HTML5 / CSS3 / Vanilla JS | ES6+ | Responsive layout, client validation, dynamic preview rendering |
| **Hosting** | Vercel Serverless | `@vercel/python` | Serverless cloud hosting via WSGI bridge |
| **Testing** | Pytest | 9.x | Comprehensive regression and integration test suite |

---

## Project Directory Structure

```text
persevex-offer-letter-generator/
│
├── app.py                              # Main application entry point, routing, and controllers
├── certificate_service.py              # Internship certificate PDF engine and QR generation
├── email_utils.py                      # Email header and RFC recipient formatting helpers
├── environment_config.py               # Dynamic runtime environment resolution
├── requirements.txt                    # Production Python package dependencies
├── vercel.json                         # Vercel serverless function routing specification
├── pytest.ini                          # Automated test discovery and pythonpath configuration
├── schema_certificate.sql              # Supabase PostgreSQL schema definition
│
├── api/
│   └── index.py                        # Serverless entry point for Vercel deployment
│
├── database/
│   ├── config.py                       # Connection handlers & credential validators
│   ├── models.py                       # Unified data models and structures
│   └── repository.py                   # Data Access Layer (Supabase with SQLite fallback)
│
├── services/
│   ├── bulk_job_manager.py             # Cooperative job manager & cancellation coordinator
│   ├── bulk_offer_letter_service.py    # Bulk processing logic for internship offer letters
│   ├── bulk_certificate_service.py     # Bulk processing logic for internship certificates
│   ├── bulk_course_certificate_service.py # Bulk processing logic for course completion certificates
│   ├── ca_bulk_service.py              # Bulk processing logic for Campus Ambassador letters
│   ├── ca_certificate_service.py       # Bulk processing logic for Campus Ambassador certificates
│   └── course_certificate_service.py   # Single issuance & verification for course certificates
│
├── storage/
│   ├── base.py                         # Storage interface abstraction
│   ├── local_storage.py                # Local disk storage provider
│   └── s3_storage.py                   # AWS S3 storage provider with local fallback
│
├── pdf_templates/                      # Master PDF templates & graphical backgrounds
│   ├── with_hours.pdf                  # Internship offer letter with weekly hours schedule
│   ├── without_hours.pdf               # Internship offer letter without weekly hours schedule
│   ├── campus_ambassador_template.pdf  # Campus Ambassador appointment letter
│   ├── campus_ambassador_certificate.pdf # Campus Ambassador recognition certificate
│   ├── certificate_template.pdf        # Internship completion certificate
│   ├── Course Completion Certificate.pdf # Course completion certificate
│   └── certificate_clean_bg.png        # High-resolution certificate background
│
├── templates/                          # Jinja2 HTML templates
│   ├── index.html                      # Offer letter generator & bulk upload interface
│   ├── campus_ambassador_menu.html     # Campus ambassador portal navigation
│   ├── campus_ambassador.html          # Single campus ambassador appointment generator
│   ├── campus_ambassador_bulk.html     # Bulk campus ambassador spreadsheet processor
│   ├── certificate.html                # Internship completion certificate generator
│   ├── certificate_history.html        # Certificate-specific issuance table
│   ├── course_certificate.html         # Course completion certificate generator
│   ├── ca_certificate.html             # Single campus ambassador certificate generator
│   ├── ca_certificate_bulk.html        # Bulk campus ambassador certificate processor
│   ├── history.html                    # Unified multi-workflow audit & export dashboard
│   ├── login.html                      # Administrative login portal
│   ├── verify.html                     # Public certificate verification portal
│   └── _onboarding_email_control.html  # Reusable onboarding email modal component
│
├── static/                             # Frontend static resources
│   ├── style.css                       # Responsive design stylesheet (Grid/Flexbox/Clamp)
│   ├── persevex-icon.png               # Official Persevex brand icon
│   ├── msme-logo.png                   # MSME registration badge
│   ├── startup-india-logo.png          # Startup India recognition badge
│   ├── untitled-design.png             # Public verification badge logo
│   ├── certificate_clean_bg.png        # Certificate preview asset
│   ├── onboarding_email.js             # Onboarding email dispatch handler
│   └── fonts/                          # Embedded TrueType typography
│       ├── NotoSans-Regular.ttf
│       └── OpenSans-Regular.ttf
│
├── docs/
│   ├── assets/                         # Original project illustrations & animations
│   │   ├── hero-banner.svg
│   │   ├── platform-overview.svg
│   │   ├── offer-letter-pipeline.svg
│   │   ├── certificate-verification.svg
│   │   ├── bulk-processing-engine.svg
│   │   ├── email-delivery-sync.svg
│   │   ├── security-architecture.svg
│   │   ├── workflow-infographic.svg
│   │   ├── tech-architecture.svg
│   │   ├── bulk-workflow-animation.gif
│   │   └── qr-verification-animation.gif
│   └── screenshots/                    # Authentic application workflow screenshots
│       ├── offer-letter.png
│       ├── ca-offer-letter.png
│       ├── internship-certificate.png
│       ├── ca-certificate.png
│       ├── course-certificate.png
│       ├── admin-login.png
│       └── persevex-app-workflow.gif
│
├── migrations/                         # PostgreSQL / Supabase schema migrations
│
└── tests/                              # Regression & synchronization test suite
    ├── test_workflow_regressions.py     # End-to-end workflow regressions & safety assertions
    └── test_history_synchronization.py  # Supabase / SQLite sync & CRUD integrity tests
```

---


## Installation &amp; Local Setup

### Prerequisites

- **Python**: Version 3.12 or higher installed
- **Git**: Installed and available in PATH
- **Package Manager**: `pip` (included with standard Python installations)

### 1. Clone the Repository

```bash
git clone https://github.com/JILLELLARAGHUNATH/persevex-offer-letter-generator.git
cd persevex-offer-letter-generator
```

### 2. Configure a Virtual Environment

**Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env.development` file in the project root:

```env
# Application Runtime
PERSEVEX_ENV=development
PERSEVEX_SESSION_SECRET=your-random-session-secret-key

# Administrative Credentials
PERSEVEX_LOGIN_USERNAME=your-admin-username
PERSEVEX_LOGIN_PASSWORD=your-secure-admin-password

# Email / SMTP Configuration
SENDER_EMAIL=your-organization-email@example.com
SENDER_PASSWORD=your-secure-email-password

# Cloud Database (Supabase)
# For local offline testing, placeholder values can be supplied to trigger SQLite fallback:
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-supabase-api-key

# Optional Configuration
# PERSEVEX_SQLITE_DB_PATH=certificates_local.db
# STORAGE_TYPE=local
```

### 5. Launch the Local Server

```bash
python app.py
```

Open your browser and navigate to **http://127.0.0.1:5000**.

---

## Environment Configuration

The following table documents all environment variables recognized by the application:

| Variable Name             | Required  | Default Value           | Description                                                        |
| ------------------------- | --------- | ----------------------- | ------------------------------------------------------------------ |
| `PERSEVEX_ENV`            | **Yes**   | `development`           | Operating mode: `development`, `production`, or `test`.            |
| `PERSEVEX_SESSION_SECRET` | **Yes**   | —                       | Cryptographic secret used to sign secure Flask session cookies.    |
| `PERSEVEX_LOGIN_USERNAME` | **Yes**   | —                       | Admin username required to authenticate via `/login`.              |
| `PERSEVEX_LOGIN_PASSWORD` | **Yes**   | —                       | Admin password required to authenticate via `/login`.              |
| `SENDER_EMAIL`            | For Email | —                       | Outbound SMTP sender email address (e.g., GoDaddy / SecureServer). |
| `SENDER_PASSWORD`         | For Email | —                       | Outbound SMTP account password or app-specific password.           |
| `SUPABASE_URL`            | **Yes**   | —                       | Endpoint URL for the Supabase cloud PostgreSQL project.            |
| `SUPABASE_KEY`            | **Yes**   | —                       | API key (anon or service role) for Supabase access.                |
| `PERSEVEX_SQLITE_DB_PATH` | No        | `certificates_local.db` | Filesystem path for the local SQLite database fallback.            |
| `STORAGE_TYPE`            | No        | `local`                 | Storage provider mode (`local` or `s3`).                           |

> [!NOTE]
> Actual secret values should never be committed to Git. The project `.gitignore` explicitly excludes all `.env` and `.env.*` files.

---

## Usage Instructions

### 1. Generating an Offer Letter

1. Sign in through the administrator login page at `/login`.
2. Select **Offer Letter** from the primary navigation bar.
3. Choose **With Hours** (includes weekly schedule) or **Without Hours**.
4. Fill in candidate details: Full Name, Email, Internship Track, and Tenure Dates.
5. Select a stipend option (None, a preset tier, or enter a Custom amount).
6. Click **Generate Letter** to inspect the real-time PDF preview.
7. Click **Send to Student** to dispatch the email directly, or **Download PDF** for manual archiving.

### 2. Processing Bulk Spreadsheets

1. Switch to the **Bulk** tab on any document workflow.
2. Download the sample template to inspect required column headers.
3. Upload your completed `.xlsx`, `.xls`, or `.csv` file.
4. Review the parsed candidate table and isolated invalid rows.
5. Review duplicate warnings highlighted by the database checker.
6. Select **Send New Mails Only** or **Send All Mails**, then start the dispatch.
7. If needed, click **Cancel Job** to safely abort subsequent rows without data loss.

### 3. Verifying a Certificate

1. Anyone can verify an issued certificate by scanning its embedded QR code or visiting:
   ```
   https://<your-domain>/verify/<certificate_id>
   ```
2. The verification engine checks database records and displays:
   - Validated candidate name, domain/course, and issue date.
   - Interactive certificate preview.
   - Direct link to download the verified PDF document.


### 4. Auditing &amp; Exporting History

1. Navigate to the **History** dashboard.
2. Filter records by document type (Internship Offers, CA Offers, Certificates, etc.).
3. Search for specific records by student name, email, or certificate ID.
4. Export the current or filtered audit table to Excel (`.xlsx`) or `.csv`.

---


## Automated Testing &amp; Quality

The repository includes a comprehensive automated test suite verifying document generation pipelines, duplicate isolation, bulk cancellation, and database synchronization.

### Executing Tests

To run the automated test suite locally:

```bash
# Execute in quiet mode
pytest -q

# Execute with detailed test-by-test reporting
pytest -v
```

### Verified Test Results

```text
======================= 252 passed, 16 subtests passed =======================
```

- **Pass Rate**: 100% (252 top-level tests and 16 parameterized subtests).
- **Test Configuration**: Directed via `pytest.ini` with `pythonpath = .` and `testpaths = tests`.
- **Isolation**: Test fixtures run in mock environments and do not modify cloud databases or dispatch real emails.

---

## Deployment Architecture

The application is architected for deployment as a Vercel Serverless Function via `@vercel/python`.

### Deployment Configuration (`vercel.json`)

```json
{
  "version": 2,
  "builds": [{ "src": "api/index.py", "use": "@vercel/python" }],
  "routes": [{ "src": "/(.*)", "dest": "api/index.py" }]
}
```

### Serverless Runtime Considerations

- **Read-Only Filesystem**: Serverless execution environments prohibit arbitrary disk writes. All temporary files (such as font extraction or scratch renders) are routed strictly through `tempfile.gettempdir()` (`/tmp`), while production PDF rendering operates directly in-memory via `io.BytesIO`.
- **Database Persistence**: Persistent records must be stored in Supabase in production to ensure accessibility across independent serverless container instances.
- **Environment Setup**: Production environment variables must be configured through the Vercel project settings dashboard.

---

## Security &amp; Data Protection

<p align="center">
  <img src="docs/assets/security-architecture.svg" alt="Security Architecture Overview" width="90%" />
</p>

- **Timing-Attack Resistance**: Authentication verifies credentials using `hmac.compare_digest` to eliminate side-channel timing disclosures.
- **Session Protection**: Flask cookies are signed using `PERSEVEX_SESSION_SECRET` with `HttpOnly` and `SameSite=Lax` flags enabled.
- **SQL Injection Prevention**: All database interactions through Supabase and SQLite utilize parameterized statements and prepared query builders.
- **Idempotency Safeguards**: Email workflows monitor `send_count` and delivery states (`SENT`, `FAILED`, `UNCERTAIN`, `PENDING`) to prevent unintended re-dispatches.
- **Responsible Disclosure**: If you discover a potential security vulnerability, please submit a responsible disclosure report to the Persevex technical team.

---

## Troubleshooting &amp; FAQ

### 1. `ValueError: SUPABASE_URL and SUPABASE_KEY must be configured.`

- **Explanation**: Supabase credentials are missing from your `.env.development` or runtime environment.
- **Solution**: Provide valid Supabase credentials, or placeholder values for local development if relying on the SQLite fallback.

### 2. `SMTP_SSL Timeout` or `SMTPAuthenticationError`

- **Explanation**: Outbound SMTP connection blocked or invalid credentials.
- **Solution**: Ensure outbound port **465** is permitted by your network firewall, and confirm that your mail provider (e.g. GoDaddy/SecureServer) app-password is up to date.

### 3. Pytest `ModuleNotFoundError: No module named 'services'`

- **Explanation**: The execution path does not include the project root.
- **Solution**: Ensure `pytest.ini` contains `pythonpath = .` and invoke pytest from the root folder.

---

## Contributing

1. **Fork** the repository on GitHub.
2. **Create a Feature Branch**: `git checkout -b feature/your-feature-name`
3. **Commit Your Changes**: Follow clean commit conventions.
4. **Run the Test Suite**: Confirm all 252 tests and 16 subtests pass (`pytest -q`).
5. **Open a Pull Request**: Provide a clear explanation of your improvements.

---

## License

All rights reserved by **Persevex LLP**. Unauthorized duplication, distribution, or commercial use of this proprietary software and its document templates is prohibited without written permission from the organization.

---

<p align="center">
  <img src="static/persevex-icon.png" alt="Persevex" width="44" />
  <br />
  <sub>Built with pride for <strong>Persevex LLP</strong> — Empowering emerging professionals.</sub>
</p>
