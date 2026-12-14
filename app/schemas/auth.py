from pydantic import BaseModel, EmailStr, Field

class RequestOTP(BaseModel):
    email: EmailStr

class VerifyOTP(BaseModel):
    email: EmailStr
    code: str = Field(..., min_length=6, max_length=6)

class LoginPinRequest(BaseModel):
    pin: str = Field(..., min_length=6, max_length=6, description="PIN único de 6 dígitos del evaluador")