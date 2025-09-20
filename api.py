from fastapi import FastAPI, HTTPException
from typing import List, Optional
from pydantic import BaseModel
from models import UserProfile, MatchResult
from matching_engine import MatchingEngine

app = FastAPI(title="Queer Dating App Matching API", version="1.0.0")

# Initialize matching engine
matching_engine = MatchingEngine(min_match_score=0.6, max_matches=10)

class CreateProfileRequest(BaseModel):
    name: str
    age: int
    location: str
    bio: str
    gender_identity: str
    sexual_orientation: str
    relationship_type: str
    interests: List[str]
    dealbreakers: List[str]
    looking_for: List[str]
    pronouns: str
    age_range_min: int = 18
    age_range_max: int = 100
    preferred_genders: List[str] = []
    preferred_orientations: List[str] = []

class MatchRequest(BaseModel):
    user_id: str
    exclude_ids: Optional[List[str]] = None

@app.get("/")
async def root():
    return {"message": "Queer Dating App Matching API", "version": "1.0.0"}

@app.post("/profiles/", response_model=dict)
async def create_profile(profile_data: CreateProfileRequest):
    """Create a new user profile."""
    try:
        # Convert string enums to actual enum values
        from models import GenderIdentity, SexualOrientation, RelationshipType
        
        profile = UserProfile(
            id=f"user_{len(matching_engine.user_profiles) + 1}",
            name=profile_data.name,
            age=profile_data.age,
            location=profile_data.location,
            bio=profile_data.bio,
            gender_identity=GenderIdentity(profile_data.gender_identity),
            sexual_orientation=SexualOrientation(profile_data.sexual_orientation),
            relationship_type=RelationshipType(profile_data.relationship_type),
            interests=profile_data.interests,
            dealbreakers=profile_data.dealbreakers,
            looking_for=profile_data.looking_for,
            pronouns=profile_data.pronouns,
            age_range_min=profile_data.age_range_min,
            age_range_max=profile_data.age_range_max,
            preferred_genders=[GenderIdentity(g) for g in profile_data.preferred_genders],
            preferred_orientations=[SexualOrientation(o) for o in profile_data.preferred_orientations]
        )
        
        matching_engine.add_user_profile(profile)
        
        return {
            "message": "Profile created successfully",
            "user_id": profile.id,
            "profile": profile.dict()
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/profiles/{user_id}", response_model=UserProfile)
async def get_profile(user_id: str):
    """Get a user profile by ID."""
    if user_id not in matching_engine.user_profiles:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    return matching_engine.user_profiles[user_id]

@app.post("/matches/", response_model=MatchResult)
async def get_matches(request: MatchRequest):
    """Get matches for a user."""
    if request.user_id not in matching_engine.user_profiles:
        raise HTTPException(status_code=404, detail="User profile not found")
    
    matches = matching_engine.find_matches(
        request.user_id, 
        exclude_ids=request.exclude_ids or []
    )
    
    return matches

@app.get("/matches/{user_id}/{match_user_id}", response_model=dict)
async def get_match_explanation(user_id: str, match_user_id: str):
    """Get detailed explanation for why two users are matched."""
    explanation = matching_engine.get_match_explanation(user_id, match_user_id)
    
    if not explanation:
        raise HTTPException(status_code=404, detail="Match explanation not found")
    
    return {
        "user_id": user_id,
        "match_user_id": match_user_id,
        "score": explanation.score,
        "reasons": explanation.reasons,
        "compatibility_factors": explanation.compatibility_factors
    }

@app.get("/stats/", response_model=dict)
async def get_matching_stats():
    """Get matching pool statistics."""
    return matching_engine.get_matching_stats()

@app.delete("/profiles/{user_id}")
async def delete_profile(user_id: str):
    """Delete a user profile."""
    if user_id not in matching_engine.user_profiles:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    matching_engine.remove_user_profile(user_id)
    return {"message": "Profile deleted successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
