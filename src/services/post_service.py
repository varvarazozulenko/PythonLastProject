from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import HTTPException, status

from models import Post, User, UserRole
from schemas import PostCreate


class PostService:
    @staticmethod
    def get_all(session: Session, limit: int = 100, offset: int = 0) -> list[Post]:
        return list(session.execute(select(Post).offset(offset).limit(limit)).scalars().all())

    @staticmethod
    def get_by_id(session: Session, post_id: int) -> Post:
        post = session.get(Post, post_id)
        if not post:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Пост не найден")
        return post

    @staticmethod
    def create_post(session: Session, data: PostCreate, author_id: int) -> Post:
        post = Post(title=data.title, content=data.content, user_id=author_id)
        session.add(post)
        session.commit()
        session.refresh(post)
        return post

    @staticmethod
    def delete_post(session: Session, post_id: int, current_user: User) -> None:
        post = PostService.get_by_id(session, post_id)
        if post.user_id != current_user.id and current_user.role not in [UserRole.ADMIN.value, UserRole.MODERATOR.value]:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Нет прав на удаление этого поста")
        session.delete(post)
        session.commit()
