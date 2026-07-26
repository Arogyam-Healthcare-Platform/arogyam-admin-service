from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List
from app.infrastructure.db.session import get_db
from app.domain.entities.admin import (
    DoctorVerificationModel,
    VerificationStatus,
    CreateVerificationRequest,
    VerificationResponse,
    RejectVerificationRequest
)

router = APIRouter(prefix="/api/v1/admin", tags=["Admin"])

@router.post("/verifications", response_model=VerificationResponse, status_code=status.HTTP_201_CREATED)
def submit_verification(req: CreateVerificationRequest, db: Session = Depends(get_db)):
    verification = DoctorVerificationModel(
        doctor_id=req.doctor_id,
        medical_registration_id=req.medical_registration_id,
        national_id=req.national_id,
        status=VerificationStatus.PENDING
    )
    db.add(verification)
    db.commit()
    db.refresh(verification)
    return verification

@router.get("/verifications/pending", response_model=List[VerificationResponse])
def get_pending_verifications(db: Session = Depends(get_db)):
    return db.query(DoctorVerificationModel).filter(DoctorVerificationModel.status == VerificationStatus.PENDING).all()

@router.post("/verifications/{verification_id}/verify", response_model=VerificationResponse)
def verify_doctor(verification_id: str, admin_id: str = "admin_super", db: Session = Depends(get_db)):
    ver = db.query(DoctorVerificationModel).filter(DoctorVerificationModel.id == verification_id).first()
    if not ver:
        raise HTTPException(status_code=404, detail="Verification request not found")
    
    ver.status = VerificationStatus.VERIFIED
    ver.reviewed_by = admin_id
    ver.reviewed_at = datetime.utcnow()
    db.commit()
    db.refresh(ver)
    return ver

@router.post("/verifications/{verification_id}/reject", response_model=VerificationResponse)
def reject_doctor(verification_id: str, req: RejectVerificationRequest, admin_id: str = "admin_super", db: Session = Depends(get_db)):
    ver = db.query(DoctorVerificationModel).filter(DoctorVerificationModel.id == verification_id).first()
    if not ver:
        raise HTTPException(status_code=404, detail="Verification request not found")
    
    ver.status = VerificationStatus.REJECTED
    ver.rejection_reason = req.reason
    ver.reviewed_by = admin_id
    ver.reviewed_at = datetime.utcnow()
    db.commit()
    db.refresh(ver)
    return ver

@router.get("/stats/overview")
def get_stats_overview(db: Session = Depends(get_db)):
    total = db.query(DoctorVerificationModel).count()
    pending = db.query(DoctorVerificationModel).filter(DoctorVerificationModel.status == VerificationStatus.PENDING).count()
    verified = db.query(DoctorVerificationModel).filter(DoctorVerificationModel.status == VerificationStatus.VERIFIED).count()
    rejected = db.query(DoctorVerificationModel).filter(DoctorVerificationModel.status == VerificationStatus.REJECTED).count()
    
    return {
        "totalVerifications": total,
        "pendingVerifications": pending,
        "verifiedDoctors": verified,
        "rejectedDoctors": rejected
    }
