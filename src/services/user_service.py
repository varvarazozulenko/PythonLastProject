from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import HTTPException, status

from models import User, UserRole
from schemas import UserRegister, UserRoleUpdate
from security import hash_password, verify_password


class UserService:
    @staticmethod
    def get_by_email(session: Session, email: str) -> User | None:
        return session.execute(select(User).where(User.email == email)).scalar_one_or_none()

    @staticmethod
    def get_by_id(session: Session, user_id: int) -> User | None:
        return session.get(User, user_id)

    @staticmethod
    def create_user(session: Session, data: UserRegister) -> User:
        if UserService.get_by_email(session, data.email):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email уже занят"
            )
        user = User(
            email=data.email,
            hashed_password=hash_password(data.password),
            role=UserRole.USER.value,
        )
        session.add(user)
        session.commit()
        session.refresh(user)
        return user

    @staticmethod
    def authenticate(session: Session, email: str, password: str) -> User:
        user = UserService.get_by_email(session, email)
        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Неверный email или пароль"
            )
        return user

    @staticmethod
    def update_role(session: Session, user_id: int, data: UserRoleUpdate) -> User:
        user = UserService.get_by_id(session, user_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Пользователь не найден")
        user.role = data.role.value
        session.commit()
        session.refresh(user)
        return user