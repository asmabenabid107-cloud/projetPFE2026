from pydantic import BaseModel, EmailStr

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    role: str
    is_approved: bool
    is_active: bool

    class Config:
        from_attributes = True
