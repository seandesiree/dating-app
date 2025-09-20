import numpy as np
from sentence_transformers import SentenceTransformer
from typing import List, Dict, Any
import json
from models import UserProfile

class ProfileEmbedder:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize the embedding model for user profiles.
        Using a lightweight model that's good for semantic similarity.
        """
        self.model = SentenceTransformer(model_name)
        self.embeddings_cache = {}
    
    def create_profile_text(self, profile: UserProfile) -> str:
        """
        Convert user profile into a text representation for embedding.
        This is crucial for capturing the essence of what makes someone compatible.
        """
        # Combine all text fields that matter for compatibility
        profile_text = f"""
        Bio: {profile.bio}
        Gender Identity: {profile.gender_identity.value}
        Sexual Orientation: {profile.sexual_orientation.value}
        Relationship Type: {profile.relationship_type.value}
        Interests: {', '.join(profile.interests)}
        Looking For: {', '.join(profile.looking_for)}
        Pronouns: {profile.pronouns}
        """
        
        # Add dealbreakers as negative context
        if profile.dealbreakers:
            profile_text += f" Dealbreakers: {', '.join(profile.dealbreakers)}"
        
        return profile_text.strip()
    
    def get_embedding(self, profile: UserProfile) -> np.ndarray:
        """
        Get vector embedding for a user profile.
        """
        profile_id = profile.id
        
        # Check cache first
        if profile_id in self.embeddings_cache:
            return self.embeddings_cache[profile_id]
        
        # Create text representation and embed
        profile_text = self.create_profile_text(profile)
        embedding = self.model.encode(profile_text)
        
        # Cache the embedding
        self.embeddings_cache[profile_id] = embedding
        
        return embedding
    
    def get_similarity(self, profile1: UserProfile, profile2: UserProfile) -> float:
        """
        Calculate cosine similarity between two user profiles.
        Returns a value between 0 and 1, where 1 is most similar.
        """
        emb1 = self.get_embedding(profile1)
        emb2 = self.get_embedding(profile2)
        
        # Calculate cosine similarity
        similarity = np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))
        return float(similarity)
    
    def batch_embed_profiles(self, profiles: List[UserProfile]) -> Dict[str, np.ndarray]:
        """
        Efficiently embed multiple profiles at once.
        """
        profile_texts = []
        profile_ids = []
        
        for profile in profiles:
            profile_texts.append(self.create_profile_text(profile))
            profile_ids.append(profile.id)
        
        # Batch encode for efficiency
        embeddings = self.model.encode(profile_texts)
        
        # Cache and return
        result = {}
        for i, profile_id in enumerate(profile_ids):
            self.embeddings_cache[profile_id] = embeddings[i]
            result[profile_id] = embeddings[i]
        
        return result
