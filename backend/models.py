from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean, Text, ARRAY, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from typing import List
import uuid

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    orcid_id = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    expertise_tags = Column(ARRAY(String), default=[])
    pbar_vector = Column(JSON, nullable=False)  # {p: float, r: float, c: float}
    mentorship_available = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    artifacts = relationship("Artifact", back_populates="user")
    comments = relationship("Comment", back_populates="author")
    validations = relationship("Validation", back_populates="reviewer")

class Artifact(Base):
    __tablename__ = "artifacts"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    abstract = Column(Text)
    doi = Column(String)
    platform_submission_id = Column(String)
    pbar_vector = Column(JSON, nullable=False)  # {p: float, r: float, c: float}
    tags = Column(ARRAY(String), default=[])
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="artifacts")
    comments = relationship("Comment", back_populates="artifact")
    validations = relationship("Validation", back_populates="artifact")

class Comment(Base):
    __tablename__ = "comments"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    body = Column(Text, nullable=False)
    artifact_id = Column(String, ForeignKey("artifacts.id"), nullable=False)
    author_id = Column(String, ForeignKey("users.id"), nullable=False)
    parent_id = Column(String, ForeignKey("comments.id"), nullable=True)  # For threaded comments
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    artifact = relationship("Artifact", back_populates="comments")
    author = relationship("User", back_populates="comments")
    parent = relationship("Comment", remote_side=[id])
    replies = relationship("Comment", back_populates="parent")

class Validation(Base):
    __tablename__ = "validations"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    artifact_id = Column(String, ForeignKey("artifacts.id"), nullable=False)
    reviewer_id = Column(String, ForeignKey("users.id"), nullable=False)
    verdict = Column(String, nullable=False)  # 'reproducible' or 'not_reproducible'
    score = Column(Float, nullable=False)  # 0.0 to 1.0
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    artifact = relationship("Artifact", back_populates="validations")
    reviewer = relationship("User", back_populates="validations")
