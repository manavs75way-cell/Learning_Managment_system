from fastapi import APIRouter, Depends
from app.core.security import get_current_user
from app.core.dependencies import require_role
from app.db.models.user import User

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me")
async def read_me(
    user: User = Depends(get_current_user)
):
    return {
        "id": user.id,
        "email": user.email,
        "role": user.role,
    }

@router.get("/instructor-only")
async def instructor_only(
    user: User = Depends(require_role("INSTRUCTOR"))
):
    return {"message": "Welcome instructor"}
