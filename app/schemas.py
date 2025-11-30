from typing import Dict, Any, Optional

from pydantic import BaseModel, Field


class ProfileBase(BaseModel):
    name: str = Field(..., description="Profile name")
    model: str = Field(..., description="Target model identifier")
    system_prompt: Optional[str] = Field(None, description="System prompt for the assistant")
    parameters: Dict[str, Any] = Field(default_factory=dict, description="Model parameters")


class ProfileCreate(ProfileBase):
    pass


class ProfileUpdate(BaseModel):
    name: Optional[str] = Field(None, description="Profile name")
    model: Optional[str] = Field(None, description="Target model identifier")
    system_prompt: Optional[str] = Field(None, description="System prompt for the assistant")
    parameters: Optional[Dict[str, Any]] = Field(None, description="Model parameters")


class ProfileRead(ProfileBase):
    id: int

    class Config:
        orm_mode = True
