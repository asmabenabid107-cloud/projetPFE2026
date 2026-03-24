from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, require_admin
from app.models.user import User
from app.schemas.user import UserOut
from app.core.email_service import send_courier_approved_email  # ✅ bon import

router = APIRouter()

@router.get("/pending", response_model=list[UserOut])
def list_pending_couriers(
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    return (
        db.query(User)
        .filter(User.role == "courier", User.is_approved == False, User.is_active == True)
        .order_by(User.id.desc())
        .all()
    )

@router.get("/approved", response_model=list[UserOut])
def list_approved_couriers(
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    return (
        db.query(User)
        .filter(User.role == "courier", User.is_approved == True, User.is_active == True)
        .order_by(User.id.desc())
        .all()
    )

@router.post("/{courier_id}/approve")
def approve_courier(
    courier_id: int,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    courier = db.query(User).filter(User.id == courier_id, User.role == "courier").first()
    if not courier:
        raise HTTPException(status_code=404, detail="Courier not found")

    courier.is_approved = True
    db.commit()

    # ✅ email
    send_courier_approved_email(courier.email)

    return {"message": "Approved"}

@router.delete("/{courier_id}")
def delete_courier(
    courier_id: int,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin),
):
    courier = db.query(User).filter(User.id == courier_id, User.role == "courier").first()
    if not courier:
        raise HTTPException(status_code=404, detail="Courier not found")

    db.delete(courier)
    db.commit()
    return {"message": "Deleted"}