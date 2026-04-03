from fastapi import APIRouter, HTTPException
from bson import ObjectId
from datetime import datetime

from app.db.mongo import db
from app.schemas.user import ProfileUpdate

router = APIRouter(prefix="/profile", tags=["Profile"])


@router.get("/{user_id}")
async def get_profile(user_id: str):
    if not ObjectId.is_valid(user_id):
        raise HTTPException(status_code=400, detail="Invalid user ID")

    user = await db.users.find_one({"_id": ObjectId(user_id)})

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "full_name": user.get("full_name"),
        "email": user.get("email"),
        "dob": user.get("dob"),
        "phone": user.get("phone"),
        "level": user.get("level"),
        "updated_at": user.get("updated_at"),
    }


@router.put("/{user_id}")
async def update_profile(user_id: str, profile: ProfileUpdate):
    if not ObjectId.is_valid(user_id):
        raise HTTPException(status_code=400, detail="Invalid user ID")

    update_data = {k: v for k, v in profile.dict().items() if v is not None}

    if not update_data:
        raise HTTPException(status_code=400, detail="No data to update")

    update_data["updated_at"] = datetime.utcnow()

    await db.users.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": update_data}
    )

    return {"message": "Profile updated successfully"}
