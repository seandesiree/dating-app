#!/usr/bin/env python3
"""
Test script to demonstrate the API functionality.
"""

import requests
import json
import time

API_BASE = "http://localhost:8000"

def test_api():
    """Test the matching API endpoints."""
    print("🧪 Testing Queer Dating App Matching API")
    print("=" * 50)
    
    # Test 1: Create a profile
    print("1. Creating a new profile...")
    profile_data = {
        "name": "Test User",
        "age": 26,
        "location": "San Francisco, CA",
        "bio": "Software developer who loves hiking, art, and meaningful conversations. Looking for someone who shares my values and sense of adventure.",
        "gender_identity": "non_binary",
        "sexual_orientation": "pansexual",
        "relationship_type": "monogamous",
        "interests": ["programming", "hiking", "art", "coffee", "books"],
        "dealbreakers": ["smoking", "intolerance"],
        "looking_for": ["adventure", "intellectual connection", "shared values"],
        "pronouns": "they/them",
        "age_range_min": 22,
        "age_range_max": 32,
        "preferred_genders": ["non_binary", "woman", "man"],
        "preferred_orientations": ["pansexual", "bisexual", "queer"]
    }
    
    try:
        response = requests.post(f"{API_BASE}/profiles/", json=profile_data)
        if response.status_code == 200:
            result = response.json()
            user_id = result["user_id"]
            print(f"✅ Profile created successfully! User ID: {user_id}")
        else:
            print(f"❌ Failed to create profile: {response.status_code}")
            print(response.text)
            return
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to API. Make sure to run 'python api.py' first.")
        return
    
    # Test 2: Get matches
    print("\n2. Getting matches...")
    try:
        response = requests.post(f"{API_BASE}/matches/", json={"user_id": user_id})
        if response.status_code == 200:
            matches = response.json()
            print(f"✅ Found {len(matches['matches'])} matches")
            for i, match in enumerate(matches['matches'][:3], 1):
                print(f"   {i}. Match ID: {match['user_id']} (Score: {match['score']:.2f})")
                print(f"      Reasons: {', '.join(match['reasons'][:2])}")
        else:
            print(f"❌ Failed to get matches: {response.status_code}")
    except Exception as e:
        print(f"❌ Error getting matches: {e}")
    
    # Test 3: Get stats
    print("\n3. Getting matching pool statistics...")
    try:
        response = requests.get(f"{API_BASE}/stats/")
        if response.status_code == 200:
            stats = response.json()
            print(f"✅ Pool stats: {stats['total_users']} users")
            print(f"   Gender distribution: {stats['gender_distribution']}")
        else:
            print(f"❌ Failed to get stats: {response.status_code}")
    except Exception as e:
        print(f"❌ Error getting stats: {e}")
    
    print("\n🎉 API test completed!")

if __name__ == "__main__":
    test_api()
