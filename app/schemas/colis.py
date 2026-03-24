
# ══════════════════════════════════════════════════════
from pydantic import BaseModel
from typing import Optional, List, Any
from datetime import datetime
import random, string

def generate_tracking_number():
    return "MZ-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=10))

class ColisBase(BaseModel):
    adresse_livraison:      str
    nom_destinataire:       str
    telephone_destinataire: str
    email_destinataire:     Optional[str]   = None
    poids:                  float
    statut:                 Optional[str]   = "en_attente"
    prix:                   float
    prix_free:              Optional[float] = None   # ← NOUVEAU
    produits:               Optional[List[Any]] = None  # ← NOUVEAU

class ColisCreate(ColisBase):
    numero_suivi: Optional[str] = None

class ColisUpdate(BaseModel):
    adresse_livraison:      Optional[str]       = None
    nom_destinataire:       Optional[str]       = None
    telephone_destinataire: Optional[str]       = None
    email_destinataire:     Optional[str]       = None
    poids:                  Optional[float]     = None
    statut:                 Optional[str]       = None
    prix:                   Optional[float]     = None
    prix_free:              Optional[float]     = None   # ← NOUVEAU
    produits:               Optional[List[Any]] = None   # ← NOUVEAU

class ColisResponse(ColisBase):
    id:           int
    numero_suivi: str
    shipper_id:   int
    admin_note:   Optional[str] = None   # ← NOUVEAU
    created_at:   datetime
    updated_at:   datetime

    class Config:
        from_attributes = True