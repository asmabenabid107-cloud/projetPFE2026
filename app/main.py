from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.admin_couriers import router as admin_couriers_router
from app.db.base import Base
from app.db.session import engine, SessionLocal
from app.core.config import settings
from app.core.security import hash_password

from app.models.user import User
from app.models.colis import Colis 

from app.api.routes.auth import router as auth_router
from app.api.routes.admin_shippers import router as admin_shippers_router
from app.api.routes.admin_stats import router as admin_stats_router
from app.api.routes.admin_colis import router as admin_colis_router
from app.api.routes.colis import router as colis_router

app = FastAPI(title="MZ Logistic API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

    if settings.SEED_ADMIN_ENABLED:
        db = SessionLocal()
        try:
            exists = db.query(User).filter(User.email == settings.SEED_ADMIN_EMAIL).first()
            if not exists:
                admin = User(
                    name=settings.SEED_ADMIN_NAME,
                    email=settings.SEED_ADMIN_EMAIL,
                    phone=None,
                    password_hash=hash_password(settings.SEED_ADMIN_PASSWORD),
                    role="admin",
                    is_approved=True,
                    is_active=True,
                )
                db.add(admin)
                db.commit()
        finally:
            db.close()

app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(admin_shippers_router, prefix="/admin/shippers", tags=["admin-shippers"])
app.include_router(admin_stats_router, prefix="/admin/stats", tags=["admin-stats"])
app.include_router(admin_colis_router, tags=["admin-colis"])


app.include_router(colis_router)
app.include_router(admin_couriers_router, prefix="/admin/couriers", tags=["admin-couriers"])

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/")
def root():
    return {"message": "MZ Logistic API. Go to /docs"}