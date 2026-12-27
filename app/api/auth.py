
import secrets

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.models.profile import UserProfile

router = APIRouter()

# Store user profiles using their tokens
user_profiles = {}

security = HTTPBearer()


# Verify token and return user profile
def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    if token not in user_profiles:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    return user_profiles[token]


# Verify token and return the token itself
def get_current_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    if token not in user_profiles:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    return token


# Create user authentication token
@router.post("/eval/token")
def create_token(profile: UserProfile):
    token = secrets.token_urlsafe(32)

    user_profiles[token] = profile

    return {
        "token": token,
        "profile": profile
    }


# Get authenticated user profile
@router.get("/profile")
def get_profile(
    profile: UserProfile = Depends(verify_token)
):
    return {
        "message": "Authenticated successfully",
        "profile": profile
    }
