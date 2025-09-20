from typing import List, Dict, Any, Optional
import numpy as np
from models import UserProfile, MatchResult, MatchScore
from vector_embeddings import ProfileEmbedder
from scoring import MatchScorer
from filters import CompatibilityFilters

class MatchingEngine:
    """
    Main matching engine that finds high-quality matches for users.
    Only returns matches above a certain threshold to maintain quality.
    """
    
    def __init__(self, min_match_score: float = 0.6, max_matches: int = 10):
        self.embedder = ProfileEmbedder()
        self.scorer = MatchScorer(self.embedder)
        self.min_match_score = min_match_score  # Only show high-quality matches
        self.max_matches = max_matches
        self.user_profiles: Dict[str, UserProfile] = {}
    
    def add_user_profile(self, profile: UserProfile):
        """Add a user profile to the matching pool."""
        self.user_profiles[profile.id] = profile
    
    def add_user_profiles(self, profiles: List[UserProfile]):
        """Add multiple user profiles to the matching pool."""
        for profile in profiles:
            self.add_user_profile(profile)
    
    def find_matches(self, user_id: str, exclude_ids: List[str] = None) -> MatchResult:
        """
        Find high-quality matches for a user.
        Only returns matches above the minimum score threshold.
        """
        if user_id not in self.user_profiles:
            return MatchResult(
                matches=[],
                total_potential_matches=0,
                filters_applied={}
            )
        
        user_profile = self.user_profiles[user_id]
        exclude_ids = exclude_ids or []
        
        # Get all potential candidates (excluding the user and excluded profiles)
        candidates = [
            profile for profile_id, profile in self.user_profiles.items()
            if profile_id != user_id and profile_id not in exclude_ids
        ]
        
        if not candidates:
            return MatchResult(
                matches=[],
                total_potential_matches=0,
                filters_applied={}
            )
        
        # Score all candidates
        match_scores = self.scorer.batch_score_matches(user_profile, candidates)
        
        # Filter for high-quality matches only
        high_quality_matches = [
            score for score in match_scores 
            if score.score >= self.min_match_score
        ]
        
        # Sort by score (highest first)
        high_quality_matches.sort(key=lambda x: x.score, reverse=True)
        
        # Limit to max_matches
        top_matches = high_quality_matches[:self.max_matches]
        
        return MatchResult(
            matches=top_matches,
            total_potential_matches=len(candidates),
            filters_applied={
                'min_score_threshold': self.min_match_score,
                'max_matches': self.max_matches,
                'excluded_count': len(exclude_ids)
            }
        )
    
    def get_match_explanation(self, user_id: str, match_user_id: str) -> Optional[MatchScore]:
        """
        Get detailed explanation for why two users are matched.
        """
        if user_id not in self.user_profiles or match_user_id not in self.user_profiles:
            return None
        
        user_profile = self.user_profiles[user_id]
        match_profile = self.user_profiles[match_user_id]
        
        return self.scorer.calculate_match_score(user_profile, match_profile)
    
    def update_user_profile(self, profile: UserProfile):
        """Update an existing user profile."""
        if profile.id in self.user_profiles:
            self.user_profiles[profile.id] = profile
            # Clear embedding cache for this user
            if profile.id in self.embedder.embeddings_cache:
                del self.embedder.embeddings_cache[profile.id]
    
    def remove_user_profile(self, user_id: str):
        """Remove a user profile from the matching pool."""
        if user_id in self.user_profiles:
            del self.user_profiles[user_id]
        if user_id in self.embedder.embeddings_cache:
            del self.embedder.embeddings_cache[user_id]
    
    def get_matching_stats(self) -> Dict[str, Any]:
        """Get statistics about the matching pool."""
        total_users = len(self.user_profiles)
        
        # Gender distribution
        gender_counts = {}
        orientation_counts = {}
        
        for profile in self.user_profiles.values():
            gender = profile.gender_identity.value
            orientation = profile.sexual_orientation.value
            
            gender_counts[gender] = gender_counts.get(gender, 0) + 1
            orientation_counts[orientation] = orientation_counts.get(orientation, 0) + 1
        
        return {
            'total_users': total_users,
            'gender_distribution': gender_counts,
            'orientation_distribution': orientation_counts,
            'min_match_score': self.min_match_score,
            'max_matches_per_user': self.max_matches
        }
