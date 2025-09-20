#!/usr/bin/env python3
"""
Demo script to showcase the queer dating app matching system.
This demonstrates how the vector search and scoring works with sample data.
"""

import json
from typing import List
from models import UserProfile, GenderIdentity, SexualOrientation, RelationshipType
from matching_engine import MatchingEngine

def create_sample_profiles() -> List[UserProfile]:
    """Create sample user profiles to demonstrate the matching system."""
    
    profiles = [
        UserProfile(
            id="alex_001",
            name="Alex",
            age=25,
            location="San Francisco, CA",
            bio="Artist and activist passionate about social justice. Love hiking, poetry, and deep conversations. Looking for someone who shares my values and sense of adventure.",
            gender_identity=GenderIdentity.NON_BINARY,
            sexual_orientation=SexualOrientation.PANSEXUAL,
            relationship_type=RelationshipType.MONOGAMOUS,
            interests=["art", "activism", "hiking", "poetry", "social justice", "coffee"],
            dealbreakers=["smoking", "intolerance"],
            looking_for=["adventure", "intellectual connection", "shared values"],
            pronouns="they/them",
            is_verified=True,
            age_range_min=22,
            age_range_max=32,
            preferred_genders=[GenderIdentity.NON_BINARY, GenderIdentity.WOMAN, GenderIdentity.MAN],
            preferred_orientations=[SexualOrientation.PANSEXUAL, SexualOrientation.BISEXUAL, SexualOrientation.QUEER]
        ),
        
        UserProfile(
            id="sam_002",
            name="Sam",
            age=28,
            location="Oakland, CA",
            bio="Software engineer by day, drag performer by night. Love board games, queer history, and making people laugh. Seeking someone who appreciates both my nerdy and fabulous sides.",
            gender_identity=GenderIdentity.GENDERFLUID,
            sexual_orientation=SexualOrientation.QUEER,
            relationship_type=RelationshipType.MONOGAMOUS,
            interests=["technology", "drag", "board games", "queer history", "comedy", "dancing"],
            dealbreakers=["transphobia", "homophobia"],
            looking_for=["humor", "intelligence", "creativity"],
            pronouns="they/she",
            is_verified=True,
            age_range_min=24,
            age_range_max=35,
            preferred_genders=[GenderIdentity.NON_BINARY, GenderIdentity.GENDERFLUID, GenderIdentity.WOMAN],
            preferred_orientations=[SexualOrientation.QUEER, SexualOrientation.BISEXUAL, SexualOrientation.PANSEXUAL]
        ),
        
        UserProfile(
            id="jordan_003",
            name="Jordan",
            age=30,
            location="Berkeley, CA",
            bio="Therapist and yoga instructor. Passionate about mental health advocacy and sustainable living. Looking for a partner who values growth, authenticity, and making a positive impact.",
            gender_identity=GenderIdentity.WOMAN,
            sexual_orientation=SexualOrientation.LESBIAN,
            relationship_type=RelationshipType.MONOGAMOUS,
            interests=["yoga", "therapy", "mental health", "sustainability", "meditation", "cooking"],
            dealbreakers=["dishonesty", "lack of self-awareness"],
            looking_for=["authenticity", "emotional intelligence", "shared values"],
            pronouns="she/her",
            is_verified=True,
            age_range_min=26,
            age_range_max=38,
            preferred_genders=[GenderIdentity.WOMAN, GenderIdentity.NON_BINARY],
            preferred_orientations=[SexualOrientation.LESBIAN, SexualOrientation.BISEXUAL, SexualOrientation.QUEER]
        ),
        
        UserProfile(
            id="riley_004",
            name="Riley",
            age=24,
            location="San Francisco, CA",
            bio="Graduate student studying environmental science. Love rock climbing, indie music, and late-night conversations. Seeking someone who shares my passion for the environment and adventure.",
            gender_identity=GenderIdentity.NON_BINARY,
            sexual_orientation=SexualOrientation.BISEXUAL,
            relationship_type=RelationshipType.CASUAL,
            interests=["environmental science", "rock climbing", "indie music", "hiking", "photography"],
            dealbreakers=["climate change denial", "close-mindedness"],
            looking_for=["adventure", "intellectual curiosity", "environmental consciousness"],
            pronouns="they/them",
            is_verified=False,
            age_range_min=21,
            age_range_max=30,
            preferred_genders=[GenderIdentity.NON_BINARY, GenderIdentity.WOMAN, GenderIdentity.MAN],
            preferred_orientations=[SexualOrientation.BISEXUAL, SexualOrientation.PANSEXUAL, SexualOrientation.QUEER]
        ),
        
        UserProfile(
            id="casey_005",
            name="Casey",
            age=32,
            location="San Jose, CA",
            bio="Marketing professional and community organizer. Love dancing, trying new restaurants, and building community. Looking for someone who's outgoing, kind, and loves to have fun.",
            gender_identity=GenderIdentity.MAN,
            sexual_orientation=SexualOrientation.GAY,
            relationship_type=RelationshipType.MONOGAMOUS,
            interests=["marketing", "community organizing", "dancing", "food", "travel", "fitness"],
            dealbreakers=["negativity", "lack of ambition"],
            looking_for=["fun", "kindness", "ambition", "community involvement"],
            pronouns="he/him",
            is_verified=True,
            age_range_min=28,
            age_range_max=40,
            preferred_genders=[GenderIdentity.MAN, GenderIdentity.NON_BINARY],
            preferred_orientations=[SexualOrientation.GAY, SexualOrientation.BISEXUAL, SexualOrientation.QUEER]
        ),
        
        UserProfile(
            id="taylor_006",
            name="Taylor",
            age=27,
            location="San Francisco, CA",
            bio="Writer and coffee shop owner. Passionate about literature, queer culture, and creating safe spaces. Looking for someone who appreciates art, conversation, and the small beautiful moments in life.",
            gender_identity=GenderIdentity.WOMAN,
            sexual_orientation=SexualOrientation.LESBIAN,
            relationship_type=RelationshipType.MONOGAMOUS,
            interests=["writing", "literature", "coffee", "queer culture", "books", "art"],
            dealbreakers=["ignorance", "lack of empathy"],
            looking_for=["intellectual connection", "artistic appreciation", "emotional depth"],
            pronouns="she/her",
            is_verified=True,
            age_range_min=24,
            age_range_max=35,
            preferred_genders=[GenderIdentity.WOMAN, GenderIdentity.NON_BINARY],
            preferred_orientations=[SexualOrientation.LESBIAN, SexualOrientation.BISEXUAL, SexualOrientation.QUEER]
        )
    ]
    
    return profiles

def run_demo():
    """Run the matching system demo."""
    print("🌈 Queer Dating App Matching System Demo 🌈")
    print("=" * 50)
    
    # Create matching engine
    engine = MatchingEngine(min_match_score=0.5, max_matches=5)
    
    # Add sample profiles
    profiles = create_sample_profiles()
    engine.add_user_profiles(profiles)
    
    print(f"Loaded {len(profiles)} sample profiles")
    print()
    
    # Show matching stats
    stats = engine.get_matching_stats()
    print("📊 Matching Pool Statistics:")
    print(f"Total users: {stats['total_users']}")
    print(f"Gender distribution: {stats['gender_distribution']}")
    print(f"Orientation distribution: {stats['orientation_distribution']}")
    print()
    
    # Demo matches for each user
    for profile in profiles:
        print(f"🔍 Matches for {profile.name} ({profile.gender_identity.value}, {profile.sexual_orientation.value}):")
        print(f"   Bio: {profile.bio[:80]}...")
        
        matches = engine.find_matches(profile.id)
        
        if not matches.matches:
            print("   No high-quality matches found")
        else:
            for i, match in enumerate(matches.matches, 1):
                match_profile = next(p for p in profiles if p.id == match.user_id)
                print(f"   {i}. {match_profile.name} (Score: {match.score:.2f})")
                print(f"      {match_profile.gender_identity.value}, {match_profile.sexual_orientation.value}, {match_profile.age} years old")
                print(f"      Bio: {match_profile.bio[:60]}...")
                print(f"      Reasons: {', '.join(match.reasons[:2])}")
                print(f"      Compatibility factors:")
                for factor, score in match.compatibility_factors.items():
                    print(f"        - {factor}: {score:.2f}")
                print()
        
        print("-" * 50)
        print()
    
    # Demo detailed match explanation
    print("🔍 Detailed Match Analysis:")
    print("Why Alex and Sam are a good match:")
    explanation = engine.get_match_explanation("alex_001", "sam_002")
    if explanation:
        print(f"Overall Score: {explanation.score:.2f}")
        print(f"Reasons: {', '.join(explanation.reasons)}")
        print("Compatibility Breakdown:")
        for factor, score in explanation.compatibility_factors.items():
            print(f"  - {factor}: {score:.2f}")

if __name__ == "__main__":
    run_demo()
