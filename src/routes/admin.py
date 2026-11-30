from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from dependencies import require_role
from models import User, UserRole
from schemas import UserRoleUpdate, UserResponse
from services.user_service import UserService
from core.database import get_session

router = APIRouter(prefix="/admin")

@router.get("/stats")
def get_stats(current_user: User = Depends(require_role(UserRole.ADMIN))):
    return {
        "message": "Секретная статистика админа",
        "admin_email": current_user.email
    }
    
@router.patch("/users/{user_id}/role", response_model=UserResponse)
def change_user_role(
    user_id: int,
    data: UserRoleUpdate,
    current_user: User = Depends(require_role(UserRole.ADMIN)),
    session: Session = Depends(get_session)
): 
    return UserService.update_role(session, user_id, data)


    # user = session.get(User, user_id)
    # if user is None:
    #     raise HTTPException(
    #         status_code=404,
    #         detail="User not found"
    #     )
    
    # user.role = data.role
    # session.commit()
    
    # return user 
    
