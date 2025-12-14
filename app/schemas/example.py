"""
Example schemas - replace with your actual domain schemas
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ExampleBase(BaseModel):
    """Base schema for example entity"""
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)


class ExampleCreate(ExampleBase):
    """Schema for creating an example"""
    pass


class ExampleUpdate(BaseModel):
    """Schema for updating an example"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)


class ExampleResponse(ExampleBase):
    """Schema for example response"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

