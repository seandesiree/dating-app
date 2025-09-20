from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from enum import Enum

class GenderIdentity(str, Enum):
    WOMAN = "woman"
    MAN = "man"
    NON_BINARY = "non_binary"
    GENDERFLUID = "genderfluid"
    AGENDER = "agender"
    DEMIGIRL = "demigirl"
    DEMIBOY = "demiboy"
    BIGENDER = "bigender"
    TWO_SPIRIT = "two_spirit"
    QUESTIONING = "questioning"
    OTHER = "other"

class SexualOrientation(str, Enum):
    LESBIAN = "lesbian"
    GAY = "gay"
    BISEXUAL = "bisexual"
    PANSEXUAL = "pansexual"
    ASEXUAL = "asexual"
    DEMISEXUAL = "demisexual"
    QUEER = "queer"
    QUESTIONING = "questioning"
    OTHER = "other"

class RelationshipType(str, Enum):
    MONOGAMOUS = "monogamous"
    POLYAMOROUS = "polyamorous"
    OPEN = "open"
    CASUAL = "casual"
    QUESTIONING = "questioning"

class UserProfile(BaseModel):
    id: str
    name: str
    age: int
    location: str
    bio: str
    gender_identity: GenderIdentity
    sexual_orientation: SexualOrientation
    relationship_type: RelationshipType
    interests: List[str]
    dealbreakers: List[str]
    looking_for: List[str]  # What they're looking for in a partner
    pronouns: str
    is_verified: bool = False
    last_active: Optional[str] = None
    
    # Preferences for matching
    age_range_min: int = 18
    age_range_max: int = 100
    max_distance: int = 50  # miles
    preferred_genders: List[GenderIdentity] = []
    preferred_orientations: List[SexualOrientation] = []

class MatchScore(BaseModel):
    user_id: str
    score: float
    compatibility_factors: Dict[str, float]
    reasons: List[str]

class MatchResult(BaseModel):
    matches: List[MatchScore]
    total_potential_matches: int
    filters_applied: Dict[str, Any]
