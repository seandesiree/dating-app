from typing import List, Dict, Any, Tuple
import numpy as np
from models import UserProfile, MatchScore
from vector_embeddings import ProfileEmbedder
from filters import CompatibilityFilters

class MatchScorer:
    """
    Combines vector similarity with compatibility filters to create final match scores.
    This is where we balance semantic similarity with practical compatibility.
    """
    
    def __init__(self, embedder: ProfileEmbedder):
        self.embedder = embedder
        
        # Weights for different scoring components
        # These can be tuned based on user feedback and analytics
        self.weights = {
            'vector_similarity': 0.4,      # How similar their profiles are semantically
            'age_compatibility': 0.15,     # Age preference matching
            'gender_orientation': 0.2,     # Gender/sexual orientation compatibility
            'relationship_type': 0.15,     # Relationship type alignment
            'dealbreakers': 0.1            # Absence of dealbreakers
        }
    
    def calculate_match_score(self, user_profile: UserProfile, candidate_profile: UserProfile) -> MatchScore:
        """
        Calculate comprehensive match score between two profiles.
        """
        # Get vector similarity
        vector_similarity = self.embedder.get_similarity(user_profile, candidate_profile)
        
        # Apply compatibility filters
        is_compatible, filter_scores = CompatibilityFilters.apply_filters(user_profile, candidate_profile)
        
        if not is_compatible:
            return MatchScore(
                user_id=candidate_profile.id,
                score=0.0,
                compatibility_factors=filter_scores,
                reasons=["Failed compatibility filters"]
            )
        
        # Calculate weighted score
        weighted_score = (
            self.weights['vector_similarity'] * vector_similarity +
            self.weights['age_compatibility'] * filter_scores['age'] +
            self.weights['gender_orientation'] * filter_scores['gender_orientation'] +
            self.weights['relationship_type'] * filter_scores['relationship_type'] +
            self.weights['dealbreakers'] * filter_scores['dealbreakers']
        )
        
        # Generate reasons for the match
        reasons = self._generate_match_reasons(
            vector_similarity, filter_scores, user_profile, candidate_profile
        )
        
        return MatchScore(
            user_id=candidate_profile.id,
            score=weighted_score,
            compatibility_factors={
                'vector_similarity': vector_similarity,
                **filter_scores
            },
            reasons=reasons
        )
    
    def _generate_match_reasons(self, vector_similarity: float, filter_scores: Dict[str, float], 
                               user_profile: UserProfile, candidate_profile: UserProfile) -> List[str]:
        """
        Generate human-readable reasons why these profiles match well.
        """
        reasons = []
        
        # Vector similarity reasons
        if vector_similarity > 0.8:
            reasons.append("Very similar interests and values")
        elif vector_similarity > 0.6:
            reasons.append("Compatible interests and lifestyle")
        
        # Age compatibility
        if filter_scores['age'] > 0.8:
            age_diff = abs(user_profile.age - candidate_profile.age)
            if age_diff <= 2:
                reasons.append("Very close in age")
            else:
                reasons.append("Good age compatibility")
        
        # Gender/orientation compatibility
        if filter_scores['gender_orientation'] > 0.9:
            reasons.append("Perfect gender and orientation match")
        elif filter_scores['gender_orientation'] > 0.7:
            reasons.append("Compatible gender and orientation")
        
        # Relationship type
        if filter_scores['relationship_type'] > 0.9:
            reasons.append("Same relationship goals")
        elif filter_scores['relationship_type'] > 0.7:
            reasons.append("Compatible relationship styles")
        
        # Interest overlap
        common_interests = set(user_profile.interests) & set(candidate_profile.interests)
        if len(common_interests) >= 3:
            reasons.append(f"Share {len(common_interests)} interests")
        elif len(common_interests) >= 1:
            reasons.append(f"Share interest in {', '.join(list(common_interests)[:2])}")
        
        # Looking for compatibility
        if any(term in candidate_profile.bio.lower() for term in user_profile.looking_for):
            reasons.append("Looking for similar qualities")
        
        return reasons[:3]  # Limit to top 3 reasons
    
    def batch_score_matches(self, user_profile: UserProfile, candidate_profiles: List[UserProfile]) -> List[MatchScore]:
        """
        Efficiently score multiple candidate profiles.
        """
        scores = []
        
        for candidate in candidate_profiles:
            score = self.calculate_match_score(user_profile, candidate)
            scores.append(score)
        
        return scores
