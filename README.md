# ⚙️ Arogyam Admin Microservice (Python FastAPI)

The **Arogyam Admin Service** manages doctor KYC verification workflows, medical registration reviews, and platform governance logic for administrators.

---

## 🌟 Key Features

1. **KYC Verification Pipeline**: Endpoints to list pending doctor verifications, approve registrations, or reject with reason feedback.
2. **PostgreSQL Data Store**: Tracks verification submissions, timestamps, registration IDs, and admin decision records.
3. **Kafka Event Publisher**: Emits `doctor.verified.v1` events to Kafka when a doctor is approved.

---

## 📁 Directory & File Structure (Beginner Explanation)

```
arogyam-admin-service/
├── app/
│   ├── core/
│   │   ├── config.py         # Database & Kafka environment configuration
│   │   └── security.py       # JWT verification & RBAC authorization
│   ├── domain/
│   │   └── entities/         # Admin & Verification business models
│   ├── infrastructure/
│   │   └── database.py       # SQLAlchemy database session & engine
│   ├── presentation/
│   │   └── api/
│   │       └── v1/
│   │           └── admin.py  # REST API endpoints for verifications
│   └── main.py               # FastAPI entry point & CORS configuration
├── Dockerfile                # Python containerization setup
├── requirements.txt          # Python dependencies
└── README.md                 # Documentation
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| `GET` | `/api/v1/admin/verifications` | List doctor verification submissions | Yes (ADMIN) |
| `POST` | `/api/v1/admin/verifications/{id}/verify` | Approve doctor KYC application | Yes (ADMIN) |
| `POST` | `/api/v1/admin/verifications/{id}/reject` | Reject doctor KYC with reason | Yes (ADMIN) |

---

## 🚀 How to Run Locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run server with Uvicorn
uvicorn app.main:app --port 8011 --reload
```
