import enum
import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Enum, Text, JSON
from pydantic import BaseModel
from app.infrastructure.db.session import Base

class VerificationStatus(str, enum.Enum):
    PENDING = "PENDING"
    VERIFIED = "VERIFIED"
    REJECTED = "REJECTED"

class DoctorVerificationModel(Base):
    __tablename__ = "doctor_verifications"

    id = Column(String(64), primary_key=True, default=lambda: f"ver_{uuid.uuid4().hex[:16]}")
    doctor_id = Column(String(64), nullable=False, index=True)
    medical_registration_id = Column(String(100), nullable=False)
    national_id = Column(String(100), nullable=True)
    status = Column(Enum(VerificationStatus), default=VerificationStatus.PENDING, nullable=False)
    reviewed_by = Column(String(64), nullable=True)
    rejection_reason = Column(Text, nullable=True)
    kyc_data = Column(JSON, nullable=True)
    submitted_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    reviewed_at = Column(DateTime, nullable=True)

class AdminAuditLogModel(Base):
    __tablename__ = "admin_audit_logs"

    id = Column(String(64), primary_key=True, default=lambda: f"log_{uuid.uuid4().hex[:16]}")
    admin_id = Column(String(64), nullable=False, index=True)
    action = Column(String(100), nullable=False)
    target_type = Column(String(50), nullable=False)
    target_id = Column(String(64), nullable=False)
    details = Column(Text, nullable=True)
    performed_at = Column(DateTime, default=datetime.utcnow, nullable=False)

# Pydantic Schemas
class CreateVerificationRequest(BaseModel):
    doctor_id: str
    medical_registration_id: str
    national_id: str | None = None

class VerificationResponse(BaseModel):
    id: str
    doctor_id: str
    medical_registration_id: str
    national_id: str | None = None
    status: VerificationStatus
    reviewed_by: str | None = None
    rejection_reason: str | None = None
    submitted_at: datetime
    reviewed_at: datetime | None = None

    class Config:
        from_attributes = True

class RejectVerificationRequest(BaseModel):
    reason: str
