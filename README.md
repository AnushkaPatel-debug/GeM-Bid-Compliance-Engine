# Bidwise — GeM Bid Compliance Engine

An AI-assisted procurement compliance screening platform
that combines document extraction, deterministic eligibility
rules, machine learning and officer-driven bid evaluation.

> Independent portfolio project inspired by Indian public
> procurement workflows. Not affiliated with GeM or the
> Government of India.

## Overview

Bidwise helps procurement officers review bid dossiers,
identify potential compliance issues, assess risk and
maintain an auditable evaluation workflow.

## Key Features

- PDF bid dossier ingestion and structured data extraction
- PAN, GSTIN, Udyam and EPFO information extraction
- Document-level identity consistency checks
- Page-level extraction evidence
- Rule-based compliance scoring
- Logistic Regression and LightGBM risk classification
- Procurement analytics and evaluation dashboard
- Officer-driven bid decisions and award workflow
- JWT authentication and role-based authorization
- Argon2 password hashing
- SHA-256 document fingerprinting
- SQLite persistence and audit history
- Automated security and ML tests
- Responsive dark and light interfaces

## System Architecture

```mermaid
flowchart TD
    A[React Dashboard] --> B[FastAPI REST API]
    B --> C[Authentication and Authorization]
    C --> D[Document Ingestion]
    D --> E[Structured Data Extraction]
    E --> F[Compliance Rule Engine]
    E --> G[ML Risk Classification]
    F --> H[Evaluation Results]
    G --> H
    H --> I[SQLite Database]
    I --> J[Officer Review and Audit Trail]
    J --> A
```

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React, Vite, Tailwind CSS |
| Backend | Python, FastAPI |
| Database | SQLite, SQLAlchemy |
| Machine Learning | Scikit-learn, LightGBM |
| Document Processing | PyPDF |
| Authentication | PyJWT, Argon2 |
| Testing | Pytest |
| API Documentation | OpenAPI, Swagger UI |

## Machine Learning Evaluation

The risk classification subsystem combines Logistic
Regression and LightGBM predictions.

| Model | Fusion Weight |
|---|---:|
| Logistic Regression | 52% |
| LightGBM | 48% |

### Recorded Evaluation Metrics

| Metric | Result |
|---|---:|
| Training samples | 8,000 |
| Test samples | 2,000 |
| Accuracy | 81.40% |
| Weighted F1-score | 81.67% |
| Balanced accuracy | 77.18% |
| Macro F1-score | 70.67% |

### Class-wise Performance

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Compliant | 87.18% | 83.19% | 85.14% |
| Needs Review | 76.83% | 79.40% | 78.09% |
| Non-Compliant | 37.74% | 68.97% | 48.78% |

These metrics are reported by the included evaluation
artifacts. Dataset provenance and generalization to real
procurement submissions require further validation.

The ML model supports human review and should not be
used as an autonomous procurement decision-maker.

## Screenshots

The following screenshots illustrate the project interface.
Some were captured before the latest security improvements.

### Compliance Dashboard

![Dashboard](docs/screenshots/gembid4.png)

### Document Verification

![Verification](docs/screenshots/gembid7.png)

### Document Extraction and Risk Assessment

![Risk Assessment](docs/screenshots/gembid5.png)

### Compliance Analytics

![Analytics](docs/screenshots/gembid3.png)

### Authentication Interface

![Login](docs/screenshots/gembid9.png)

## Project Structure

```text
GeM-Bid-Compliance-Engine/
├── backend/
│   ├── ml/
│   ├── services/
│   ├── security/
│   ├── scripts/
│   ├── tests/
│   ├── database.py
│   ├── server.py
│   └── requirements.txt
├── src/
│   ├── components/
│   ├── config/
│   ├── data/
│   ├── utils/
│   └── App.jsx
├── docs/
│   └── screenshots/
├── .env.example
├── package.json
└── README.md
```

## Local Installation

### 1. Clone the repository

```bash
git clone https://github.com/AnushkaPatel-debug/GeM-Bid-Compliance-Engine.git
cd GeM-Bid-Compliance-Engine
```

### 2. Configure the backend

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
```

Generate a local JWT secret:

```bash
python -c "import secrets; print('JWT_SECRET=' + secrets.token_hex(32))" > backend/.env
chmod 600 backend/.env
```

Create an officer account:

```bash
python -m backend.scripts.create_user
```

Start the API:

```bash
python -m uvicorn backend.server:app --host 127.0.0.1 --port 8000
```

API documentation:

http://127.0.0.1:8000/docs

### 3. Configure the frontend

Open another terminal in the project directory.

```bash
npm ci
cp .env.example .env
npm run dev
```

Open http://localhost:5173 and sign in using the officer
account created during backend setup.

## API Reference

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/auth/token | Authenticate user |
| GET | /api/auth/me | Retrieve user profile |
| GET | /api/bids | Retrieve bids |
| GET | /api/bids/{bid_id} | Retrieve bid details |
| POST | /api/bids/submit | Submit and evaluate dossier |
| POST | /api/verify | Verify document |
| PATCH | /api/bids/{bid_id}/status | Update bid decision |
| GET | /api/bids/{bid_id}/audit | Retrieve audit history |
| POST | /api/tenders/{tender_id}/award | Award tender |
| POST | /api/demo/reset | Administrator-only reset |
| DELETE | /api/bids/{bid_id} | Administrator-only deletion |

## Testing

```bash
pip install -r backend/requirements-dev.txt
python -m pytest backend/tests backend/test_ml_adapter.py -v
```

The test suite includes password hashing, token validation,
role enforcement, API authentication and ML adapter checks.

API regression tests use an isolated temporary database.

Frontend production build:

```bash
npm run build
```

## Security

- Passwords are hashed using Argon2.
- JWTs are signed and time-limited.
- Protected endpoints require authenticated users.
- Destructive endpoints require administrator privileges.
- Secrets and local databases are excluded from Git.
- CORS is restricted to configured origins.
- Failed frontend submissions do not generate simulated
  successful verification results.

## Current Limitations

- Government registry integrations are simulated.
- Document extraction does not establish authenticity.
- Compliance rules are scoped to a demonstration tender.
- ML performance requires independent real-world validation.
- Production-grade multi-tender authorization, rate limiting,
  and comprehensive security testing remain future work.
- Final procurement decisions require authorized human review.

## Future Roadmap

- Configurable multi-tender eligibility policies
- Independent model validation
- Authorized external registry integrations
- Enhanced document provenance tracking
- Cloud deployment
- Agent-compatible procurement screening skill

## Author

**Anushka Patel**

Computer Science and Engineering — AI & ML

- GitHub: https://github.com/AnushkaPatel-debug
- LinkedIn: https://www.linkedin.com/in/anushka-patel-04548a39b

