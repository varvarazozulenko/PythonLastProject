from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from core.database import get_session
from dependencies import get_current_user
from models import User
from schemas import PostCreate, PostResponse
from services.post_service import PostService

router = APIRouter(prefix="/posts")


@router.get("/", response_model=list[PostResponse])
def get_posts(limit: int = 100, offset: int = 0, session: Session = Depends(get_session)):
    return PostService.get_all(session, limit, offset)


@router.get("/{post_id}", response_model=PostResponse)
def get_post(post_id: int, session: Session = Depends(get_session)):
    return PostService.get_by_id(session, post_id)


@router.post("/", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
def create_post(
    data: PostCreate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    return PostService.create_post(session, data, current_user.id)


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(
    post_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    PostService.delete_post(session, post_id, current_user)