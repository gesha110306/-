import uuid
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, ConfigDict

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    user_id: Optional[uuid.UUID] = None

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class SettingsSchema(BaseModel):
    id: uuid.UUID
    theme_mode: str
    ai_temperature: float
    push_notifications_enabled: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

class UserSchema(BaseModel):
    id: uuid.UUID
    email: EmailStr
    full_name: Optional[str] = None
    is_active: bool
    created_at: datetime
    updated_at: datetime
    settings: Optional[SettingsSchema] = None

    model_config = ConfigDict(from_attributes=True)
