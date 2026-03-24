from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from sqlalchemy.orm import relationship
from app.db.base import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(120), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    phone = Column(String(30), unique=True, nullable=True)

    password_hash = Column(String(255), nullable=False)

    role = Column(String(20), nullable=False, default="shipper")
    is_approved = Column(Boolean, nullable=False, default=False)
    is_active = Column(Boolean, nullable=False, default=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # ✅ IMPORTANT: doit exister si Colis.shipper back_populates="colis"
    colis = relationship("Colis", back_populates="shipper", cascade="all, delete-orphan")

    @property
    def hashed_password(self) -> str:
        return self.password_hash