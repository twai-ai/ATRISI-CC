from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_, or_
from typing import List, Optional
import uuid

from database import get_async_db, create_tables
from models import User, Artifact, Comment, Validation
from schemas import (
    UserCreate, UserUpdate, UserResponse, UserSearchParams,
    ArtifactCreate, ArtifactUpdate, ArtifactResponse, ArtifactSearchParams,
    CommentCreate, CommentResponse,
    ValidationCreate, ValidationResponse, ArtifactStats
)

app = FastAPI(
    title="ATRISI Community API",
    description="Researcher collaboration platform for ATRISI community",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://community.atrisi.org"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables on startup
@app.on_event("startup")
async def startup_event():
    create_tables()

# Health check
@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "ATRISI Community API is running"}

# User endpoints
@app.post("/api/users", response_model=UserResponse)
async def create_user(user: UserCreate, db: AsyncSession = Depends(get_async_db)):
    # Check if user already exists
    existing_user = await db.execute(
        select(User).where(User.orcid_id == user.orcid_id)
    )
    if existing_user.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="User with this ORCID already exists")
    
    db_user = User(
        id=str(uuid.uuid4()),
        orcid_id=user.orcid_id,
        name=user.name,
        email=user.email,
        expertise_tags=user.expertise_tags,
        pbar_vector=user.pbar_vector.dict(),
        mentorship_available=user.mentorship_available
    )
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user

@app.get("/api/users/{user_id}", response_model=UserResponse)
async def get_user(user_id: str, db: AsyncSession = Depends(get_async_db)):
    user = await db.execute(select(User).where(User.id == user_id))
    user = user.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.put("/api/users/{user_id}", response_model=UserResponse)
async def update_user(user_id: str, user_update: UserUpdate, db: AsyncSession = Depends(get_async_db)):
    user = await db.execute(select(User).where(User.id == user_id))
    user = user.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    update_data = user_update.dict(exclude_unset=True)
    if "pbar_vector" in update_data:
        update_data["pbar_vector"] = update_data["pbar_vector"].dict()
    
    for field, value in update_data.items():
        setattr(user, field, value)
    
    await db.commit()
    await db.refresh(user)
    return user

@app.get("/api/users", response_model=List[UserResponse])
async def search_users(
    query: Optional[str] = Query(None),
    expertise_tags: Optional[str] = Query(None),
    mentorship_available: Optional[bool] = Query(None),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: AsyncSession = Depends(get_async_db)
):
    stmt = select(User)
    
    if query:
        stmt = stmt.where(
            or_(
                User.name.ilike(f"%{query}%"),
                User.email.ilike(f"%{query}%")
            )
        )
    
    if expertise_tags:
        tags = [tag.strip() for tag in expertise_tags.split(",")]
        stmt = stmt.where(User.expertise_tags.overlap(tags))
    
    if mentorship_available is not None:
        stmt = stmt.where(User.mentorship_available == mentorship_available)
    
    stmt = stmt.offset(offset).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()

# Artifact endpoints
@app.post("/api/artifacts", response_model=ArtifactResponse)
async def create_artifact(artifact: ArtifactCreate, db: AsyncSession = Depends(get_async_db)):
    db_artifact = Artifact(
        id=str(uuid.uuid4()),
        title=artifact.title,
        abstract=artifact.abstract,
        doi=artifact.doi,
        platform_submission_id=artifact.platform_submission_id,
        pbar_vector=artifact.pbar_vector.dict(),
        tags=artifact.tags,
        user_id=artifact.user_id
    )
    db.add(db_artifact)
    await db.commit()
    await db.refresh(db_artifact)
    return db_artifact

@app.get("/api/artifacts/{artifact_id}", response_model=ArtifactResponse)
async def get_artifact(artifact_id: str, db: AsyncSession = Depends(get_async_db)):
    artifact = await db.execute(select(Artifact).where(Artifact.id == artifact_id))
    artifact = artifact.scalar_one_or_none()
    if not artifact:
        raise HTTPException(status_code=404, detail="Artifact not found")
    
    # Get stats
    comment_count = await db.execute(
        select(func.count(Comment.id)).where(Comment.artifact_id == artifact_id)
    )
    validation_stats = await db.execute(
        select(
            func.count(Validation.id),
            func.avg(Validation.score),
            func.sum(func.case((Validation.verdict == "reproducible", 1), else_=0)),
            func.sum(func.case((Validation.verdict == "not_reproducible", 1), else_=0))
        ).where(Validation.artifact_id == artifact_id)
    )
    
    stats = validation_stats.fetchone()
    artifact.comment_count = comment_count.scalar()
    artifact.validation_avg = stats[1] if stats[1] else None
    
    return artifact

@app.put("/api/artifacts/{artifact_id}", response_model=ArtifactResponse)
async def update_artifact(artifact_id: str, artifact_update: ArtifactUpdate, db: AsyncSession = Depends(get_async_db)):
    artifact = await db.execute(select(Artifact).where(Artifact.id == artifact_id))
    artifact = artifact.scalar_one_or_none()
    if not artifact:
        raise HTTPException(status_code=404, detail="Artifact not found")
    
    update_data = artifact_update.dict(exclude_unset=True)
    if "pbar_vector" in update_data:
        update_data["pbar_vector"] = update_data["pbar_vector"].dict()
    
    for field, value in update_data.items():
        setattr(artifact, field, value)
    
    await db.commit()
    await db.refresh(artifact)
    return artifact

@app.get("/api/artifacts", response_model=List[ArtifactResponse])
async def search_artifacts(
    query: Optional[str] = Query(None),
    tags: Optional[str] = Query(None),
    user_id: Optional[str] = Query(None),
    order: str = Query("updated_at desc"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: AsyncSession = Depends(get_async_db)
):
    stmt = select(Artifact)
    
    if query:
        stmt = stmt.where(
            or_(
                Artifact.title.ilike(f"%{query}%"),
                Artifact.abstract.ilike(f"%{query}%")
            )
        )
    
    if tags:
        tag_list = [tag.strip() for tag in tags.split(",")]
        stmt = stmt.where(Artifact.tags.overlap(tag_list))
    
    if user_id:
        stmt = stmt.where(Artifact.user_id == user_id)
    
    # Order by
    if order == "updated_at desc":
        stmt = stmt.order_by(Artifact.updated_at.desc())
    elif order == "created_at desc":
        stmt = stmt.order_by(Artifact.created_at.desc())
    elif order == "title":
        stmt = stmt.order_by(Artifact.title)
    
    stmt = stmt.offset(offset).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()

# Comment endpoints
@app.post("/api/comments", response_model=CommentResponse)
async def create_comment(comment: CommentCreate, db: AsyncSession = Depends(get_async_db)):
    db_comment = Comment(
        id=str(uuid.uuid4()),
        body=comment.body,
        artifact_id=comment.artifact_id,
        author_id=comment.author_id,
        parent_id=comment.parent_id
    )
    db.add(db_comment)
    await db.commit()
    await db.refresh(db_comment)
    
    # Get author name
    author = await db.execute(select(User.name).where(User.id == comment.author_id))
    db_comment.author_name = author.scalar()
    
    return db_comment

@app.get("/api/artifacts/{artifact_id}/comments", response_model=List[CommentResponse])
async def get_artifact_comments(artifact_id: str, db: AsyncSession = Depends(get_async_db)):
    comments = await db.execute(
        select(Comment).where(Comment.artifact_id == artifact_id).order_by(Comment.created_at)
    )
    comments = comments.scalars().all()
    
    # Get author names
    for comment in comments:
        author = await db.execute(select(User.name).where(User.id == comment.author_id))
        comment.author_name = author.scalar()
    
    return comments

# Validation endpoints
@app.post("/api/validations", response_model=ValidationResponse)
async def create_validation(validation: ValidationCreate, db: AsyncSession = Depends(get_async_db)):
    # Check if user already validated this artifact
    existing = await db.execute(
        select(Validation).where(
            and_(
                Validation.artifact_id == validation.artifact_id,
                Validation.reviewer_id == validation.reviewer_id
            )
        )
    )
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="User has already validated this artifact")
    
    db_validation = Validation(
        id=str(uuid.uuid4()),
        artifact_id=validation.artifact_id,
        reviewer_id=validation.reviewer_id,
        verdict=validation.verdict,
        score=validation.score,
        notes=validation.notes
    )
    db.add(db_validation)
    await db.commit()
    await db.refresh(db_validation)
    
    # Get reviewer name
    reviewer = await db.execute(select(User.name).where(User.id == validation.reviewer_id))
    db_validation.reviewer_name = reviewer.scalar()
    
    return db_validation

@app.get("/api/artifacts/{artifact_id}/validations", response_model=List[ValidationResponse])
async def get_artifact_validations(artifact_id: str, db: AsyncSession = Depends(get_async_db)):
    validations = await db.execute(
        select(Validation).where(Validation.artifact_id == artifact_id).order_by(Validation.created_at.desc())
    )
    validations = validations.scalars().all()
    
    # Get reviewer names
    for validation in validations:
        reviewer = await db.execute(select(User.name).where(User.id == validation.reviewer_id))
        validation.reviewer_name = reviewer.scalar()
    
    return validations

@app.get("/api/artifacts/{artifact_id}/stats", response_model=ArtifactStats)
async def get_artifact_stats(artifact_id: str, db: AsyncSession = Depends(get_async_db)):
    # Get comment count
    comment_count = await db.execute(
        select(func.count(Comment.id)).where(Comment.artifact_id == artifact_id)
    )
    
    # Get validation stats
    validation_stats = await db.execute(
        select(
            func.count(Validation.id),
            func.avg(Validation.score),
            func.sum(func.case((Validation.verdict == "reproducible", 1), else_=0)),
            func.sum(func.case((Validation.verdict == "not_reproducible", 1), else_=0))
        ).where(Validation.artifact_id == artifact_id)
    )
    
    stats = validation_stats.fetchone()
    
    return ArtifactStats(
        comment_count=comment_count.scalar(),
        validation_count=stats[0],
        validation_avg=stats[1] if stats[1] else None,
        reproducible_count=stats[2] if stats[2] else 0,
        not_reproducible_count=stats[3] if stats[3] else 0
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
