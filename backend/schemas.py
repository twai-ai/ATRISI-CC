from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

# PBAR Vector type
class PBARVector(BaseModel):
    p: float = Field(..., ge=0.0, le=1.0, description="Practicality score")
    r: float = Field(..., ge=0.0, le=1.0, description="Reproducibility score")
    c: float = Field(..., ge=0.0, le=1.0, description="Credibility score")

# User schemas
class UserBase(BaseModel):
    name: str
    email: str
    expertise_tags: List[str] = []
    pbar_vector: PBARVector
    mentorship_available: bool = False

class UserCreate(UserBase):
    orcid_id: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    expertise_tags: Optional[List[str]] = None
    pbar_vector: Optional[PBARVector] = None
    mentorship_available: Optional[bool] = None

class UserResponse(UserBase):
    id: str
    orcid_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

# Artifact schemas
class ArtifactBase(BaseModel):
    title: str
    abstract: Optional[str] = None
    doi: Optional[str] = None
    platform_submission_id: Optional[str] = None
    pbar_vector: PBARVector
    tags: List[str] = []

class ArtifactCreate(ArtifactBase):
    user_id: str

class ArtifactUpdate(BaseModel):
    title: Optional[str] = None
    abstract: Optional[str] = None
    doi: Optional[str] = None
    platform_submission_id: Optional[str] = None
    pbar_vector: Optional[PBARVector] = None
    tags: Optional[List[str]] = None

class ArtifactResponse(ArtifactBase):
    id: str
    user_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None
    comment_count: int = 0
    validation_avg: Optional[float] = None

    class Config:
        from_attributes = True

# Comment schemas
class CommentBase(BaseModel):
    body: str
    artifact_id: str
    parent_id: Optional[str] = None

class CommentCreate(CommentBase):
    author_id: str

class CommentResponse(CommentBase):
    id: str
    author_id: str
    created_at: datetime
    author_name: str

    class Config:
        from_attributes = True

# Validation schemas
class ValidationBase(BaseModel):
    artifact_id: str
    verdict: str = Field(..., pattern="^(reproducible|not_reproducible)$")
    score: float = Field(..., ge=0.0, le=1.0)
    notes: Optional[str] = None

class ValidationCreate(ValidationBase):
    reviewer_id: str

class ValidationResponse(ValidationBase):
    id: str
    reviewer_id: str
    created_at: datetime
    reviewer_name: str

    class Config:
        from_attributes = True

# Stats schemas
class ArtifactStats(BaseModel):
    comment_count: int
    validation_count: int
    validation_avg: Optional[float] = None
    reproducible_count: int
    not_reproducible_count: int

# Search schemas
class UserSearchParams(BaseModel):
    query: Optional[str] = None
    expertise_tags: Optional[List[str]] = None
    mentorship_available: Optional[bool] = None
    limit: int = 20
    offset: int = 0

class ArtifactSearchParams(BaseModel):
    query: Optional[str] = None
    tags: Optional[List[str]] = None
    user_id: Optional[str] = None
    order: str = "updated_at desc"
    limit: int = 20
    offset: int = 0
