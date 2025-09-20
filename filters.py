from typing import List, Dict, Any, Tuple
from models import UserProfile, GenderIdentity, SexualOrientation
import math

class CompatibilityFilters:
    """
    Handles basic compatibility filtering before vector similarity scoring.
    This ensures we only consider truly compatible matches.
    """
    
    @staticmethod
    def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """
        Calculate distance between two points using Haversine formula.
        Returns distance in miles.
        """
        R = 3959  # Earth's radius in miles
        
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)
        
        a = (math.sin(dlat/2) * math.sin(dlat/2) + 
             math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * 
             math.sin(dlon/2) * math.sin(dlon/2))
        
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
        return R * c
    
    @staticmethod
    def age_compatibility(profile1: UserProfile, profile2: UserProfile) -> Tuple[bool, float]:
        """
        Check if profiles are within each other's age preferences.
        Returns (is_compatible, compatibility_score)
        """
        # Check if profile1's age fits profile2's preferences
        age1_fits_2 = (profile2.age_range_min <= profile1.age <= profile2.age_range_max)
        
        # Check if profile2's age fits profile1's preferences  
        age2_fits_1 = (profile1.age_range_min <= profile2.age <= profile1.age_range_max)
        
        if not (age1_fits_2 and age2_fits_1):
            return False, 0.0
        
        # Calculate age compatibility score (closer ages = higher score)
        age_diff = abs(profile1.age - profile2.age)
        max_age_diff = max(profile1.age_range_max - profile1.age_range_min, 
                          profile2.age_range_max - profile2.age_range_min)
        
        age_score = 1.0 - (age_diff / max_age_diff) if max_age_diff > 0 else 1.0
        return True, age_score
    
    @staticmethod
    def gender_orientation_compatibility(profile1: UserProfile, profile2: UserProfile) -> Tuple[bool, float]:
        """
        Check gender identity and sexual orientation compatibility.
        This is crucial for queer dating apps.
        """
        # If either profile has no gender preferences set, assume they're open
        if not profile1.preferred_genders and not profile2.preferred_genders:
            return True, 0.8  # Neutral score when no preferences set
        
        # Check if profile1's gender is in profile2's preferences
        gender1_fits_2 = (not profile2.preferred_genders or 
                         profile1.gender_identity in profile2.preferred_genders)
        
        # Check if profile2's gender is in profile1's preferences
        gender2_fits_1 = (not profile1.preferred_genders or 
                         profile2.gender_identity in profile1.preferred_genders)
        
        if not (gender1_fits_2 and gender2_fits_1):
            return False, 0.0
        
        # Calculate orientation compatibility
        orientation_score = 0.5  # Base score
        
        # Higher score for exact orientation matches
        if profile1.sexual_orientation == profile2.sexual_orientation:
            orientation_score = 1.0
        # Good score for compatible orientations
        elif (profile1.sexual_orientation in [SexualOrientation.BISEXUAL, SexualOrientation.PANSEXUAL, SexualOrientation.QUEER] or
              profile2.sexual_orientation in [SexualOrientation.BISEXUAL, SexualOrientation.PANSEXUAL, SexualOrientation.QUEER]):
            orientation_score = 0.8
        
        return True, orientation_score
    
    @staticmethod
    def relationship_type_compatibility(profile1: UserProfile, profile2: UserProfile) -> Tuple[bool, float]:
        """
        Check if relationship types are compatible.
        """
        # If either is questioning, be more flexible
        if (profile1.relationship_type == profile2.relationship_type or
            profile1.relationship_type.value == "questioning" or
            profile2.relationship_type.value == "questioning"):
            return True, 1.0
        
        # Check for compatible relationship types
        compatible_pairs = [
            (profile1.relationship_type.value, profile2.relationship_type.value)
            for profile1, profile2 in [
                (profile1, profile2), (profile2, profile1)
            ]
        ]
        
        # Monogamous matches with monogamous
        if ("monogamous" in [profile1.relationship_type.value, profile2.relationship_type.value] and
            profile1.relationship_type == profile2.relationship_type):
            return True, 1.0
        
        # Polyamorous/open can match with each other
        if (profile1.relationship_type.value in ["polyamorous", "open"] and
            profile2.relationship_type.value in ["polyamorous", "open"]):
            return True, 0.9
        
        # Casual can match with most things
        if "casual" in [profile1.relationship_type.value, profile2.relationship_type.value]:
            return True, 0.7
        
        return False, 0.0
    
    @staticmethod
    def dealbreaker_check(profile1: UserProfile, profile2: UserProfile) -> Tuple[bool, float]:
        """
        Check if either profile has dealbreakers that the other matches.
        """
        # Check if profile1 matches any of profile2's dealbreakers
        for dealbreaker in profile2.dealbreakers:
            if dealbreaker.lower() in profile1.bio.lower():
                return False, 0.0
        
        # Check if profile2 matches any of profile1's dealbreakers
        for dealbreaker in profile1.dealbreakers:
            if dealbreaker.lower() in profile2.bio.lower():
                return False, 0.0
        
        return True, 1.0
    
    @classmethod
    def apply_filters(cls, user_profile: UserProfile, candidate_profile: UserProfile) -> Tuple[bool, Dict[str, float]]:
        """
        Apply all compatibility filters to a candidate profile.
        Returns (is_compatible, filter_scores)
        """
        filter_scores = {}
        
        # Age compatibility
        age_compat, age_score = cls.age_compatibility(user_profile, candidate_profile)
        filter_scores['age'] = age_score
        if not age_compat:
            return False, filter_scores
        
        # Gender/orientation compatibility
        gender_compat, gender_score = cls.gender_orientation_compatibility(user_profile, candidate_profile)
        filter_scores['gender_orientation'] = gender_score
        if not gender_compat:
            return False, filter_scores
        
        # Relationship type compatibility
        rel_compat, rel_score = cls.relationship_type_compatibility(user_profile, candidate_profile)
        filter_scores['relationship_type'] = rel_score
        if not rel_compat:
            return False, filter_scores
        
        # Dealbreaker check
        dealbreaker_ok, dealbreaker_score = cls.dealbreaker_check(user_profile, candidate_profile)
        filter_scores['dealbreakers'] = dealbreaker_score
        if not dealbreaker_ok:
            return False, filter_scores
        
        return True, filter_scores
