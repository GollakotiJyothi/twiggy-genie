
from fastapi import APIRouter
from app.models.profile import UserProfile

router = APIRouter()


@router.post("/profile")
def create_profile(profile: UserProfile):
    return {
        "message": "Profile created successfully",
        "profile": profile
    }
