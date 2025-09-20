#!/usr/bin/env python3
"""
Simple web interface for the matching system demo.
"""

from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn
from matching_engine import MatchingEngine
from models import UserProfile, GenderIdentity, SexualOrientation, RelationshipType
from demo import create_sample_profiles

app = FastAPI(title="Queer Dating App Matching Demo")

# Initialize matching engine with sample data
matching_engine = MatchingEngine(min_match_score=0.5, max_matches=5)
sample_profiles = create_sample_profiles()
matching_engine.add_user_profiles(sample_profiles)

# Templates
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page with user selection."""
    return templates.TemplateResponse("home.html", {
        "request": request,
        "profiles": sample_profiles
    })

@app.get("/matches/{user_id}", response_class=HTMLResponse)
async def show_matches(request: Request, user_id: str):
    """Show matches for a specific user."""
    user_profile = matching_engine.user_profiles.get(user_id)
    if not user_profile:
        return HTMLResponse("User not found", status_code=404)
    
    matches = matching_engine.find_matches(user_id)
    
    return templates.TemplateResponse("matches.html", {
        "request": request,
        "user_profile": user_profile,
        "matches": matches.matches,
        "total_potential": matches.total_potential_matches
    })

@app.get("/explain/{user_id}/{match_id}", response_class=HTMLResponse)
async def explain_match(request: Request, user_id: str, match_id: str):
    """Explain why two users match."""
    explanation = matching_engine.get_match_explanation(user_id, match_id)
    if not explanation:
        return HTMLResponse("Match explanation not found", status_code=404)
    
    user_profile = matching_engine.user_profiles[user_id]
    match_profile = matching_engine.user_profiles[match_id]
    
    return templates.TemplateResponse("explanation.html", {
        "request": request,
        "user_profile": user_profile,
        "match_profile": match_profile,
        "explanation": explanation
    })

if __name__ == "__main__":
    # Create templates directory and files
    import os
    os.makedirs("templates", exist_ok=True)
    
    # Create HTML templates
    home_template = """
<!DOCTYPE html>
<html>
<head>
    <title>Queer Dating App Matching Demo</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #e91e63; text-align: center; }
        .profile-card { border: 1px solid #ddd; margin: 15px 0; padding: 20px; border-radius: 8px; background: #fafafa; }
        .profile-card h3 { margin-top: 0; color: #333; }
        .profile-info { color: #666; margin: 5px 0; }
        .bio { font-style: italic; margin: 10px 0; }
        .match-btn { background: #e91e63; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; text-decoration: none; display: inline-block; }
        .match-btn:hover { background: #c2185b; }
        .stats { background: #e8f5e8; padding: 15px; border-radius: 5px; margin: 20px 0; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🌈 Queer Dating App Matching Demo</h1>
        
        <div class="stats">
            <h3>📊 Matching Pool Statistics</h3>
            <p>Total users: {{ profiles|length }}</p>
            <p>This demo shows how our vector-based matching system finds high-quality matches using semantic similarity and compatibility filters.</p>
        </div>
        
        <h2>Select a user to see their matches:</h2>
        
        {% for profile in profiles %}
        <div class="profile-card">
            <h3>{{ profile.name }} ({{ profile.age }})</h3>
            <div class="profile-info">
                <strong>Identity:</strong> {{ profile.gender_identity.value }} | 
                <strong>Orientation:</strong> {{ profile.sexual_orientation.value }} | 
                <strong>Pronouns:</strong> {{ profile.pronouns }}
            </div>
            <div class="bio">{{ profile.bio }}</div>
            <div class="profile-info">
                <strong>Interests:</strong> {{ profile.interests|join(", ") }}
            </div>
            <a href="/matches/{{ profile.id }}" class="match-btn">Find Matches</a>
        </div>
        {% endfor %}
    </div>
</body>
</html>
    """
    
    matches_template = """
<!DOCTYPE html>
<html>
<head>
    <title>Matches for {{ user_profile.name }}</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #e91e63; }
        .user-info { background: #e8f5e8; padding: 15px; border-radius: 5px; margin: 20px 0; }
        .match-card { border: 1px solid #ddd; margin: 15px 0; padding: 20px; border-radius: 8px; background: #fafafa; }
        .match-card h3 { margin-top: 0; color: #333; }
        .score { background: #4caf50; color: white; padding: 5px 10px; border-radius: 15px; font-weight: bold; }
        .reasons { color: #666; margin: 10px 0; }
        .explain-btn { background: #2196f3; color: white; padding: 8px 16px; border: none; border-radius: 5px; cursor: pointer; text-decoration: none; display: inline-block; margin-top: 10px; }
        .explain-btn:hover { background: #1976d2; }
        .back-btn { background: #666; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; text-decoration: none; display: inline-block; }
        .back-btn:hover { background: #555; }
    </style>
</head>
<body>
    <div class="container">
        <a href="/" class="back-btn">← Back to Users</a>
        
        <h1>🔍 Matches for {{ user_profile.name }}</h1>
        
        <div class="user-info">
            <h3>{{ user_profile.name }} ({{ user_profile.age }})</h3>
            <p><strong>Identity:</strong> {{ user_profile.gender_identity.value }} | 
            <strong>Orientation:</strong> {{ user_profile.sexual_orientation.value }} | 
            <strong>Pronouns:</strong> {{ user_profile.pronouns }}</p>
            <p><em>{{ user_profile.bio }}</em></p>
        </div>
        
        {% if matches %}
            <h2>Found {{ matches|length }} high-quality matches:</h2>
            {% for match in matches %}
            <div class="match-card">
                <h3>Match #{{ loop.index }} <span class="score">{{ "%.0f"|format(match.score * 100) }}%</span></h3>
                <div class="reasons">
                    <strong>Why you match:</strong> {{ match.reasons|join(", ") }}
                </div>
                <a href="/explain/{{ user_profile.id }}/{{ match.user_id }}" class="explain-btn">See Detailed Analysis</a>
            </div>
            {% endfor %}
        {% else %}
            <h2>No high-quality matches found</h2>
            <p>This user doesn't have any matches above our quality threshold. This could be due to:</p>
            <ul>
                <li>Limited user pool in this demo</li>
                <li>Very specific preferences</li>
                <li>High quality standards (only showing 60%+ compatibility)</li>
            </ul>
        {% endif %}
        
        <div style="margin-top: 30px; padding: 15px; background: #f0f0f0; border-radius: 5px;">
            <h3>How the matching works:</h3>
            <ul>
                <li><strong>Vector Similarity:</strong> Analyzes bio, interests, and preferences using AI</li>
                <li><strong>Compatibility Filters:</strong> Checks age, gender, orientation, and relationship type</li>
                <li><strong>Quality Control:</strong> Only shows matches above 60% compatibility</li>
                <li><strong>Queer-Specific:</strong> Designed for diverse gender identities and orientations</li>
            </ul>
        </div>
    </div>
</body>
</html>
    """
    
    explanation_template = """
<!DOCTYPE html>
<html>
<head>
    <title>Match Analysis: {{ user_profile.name }} & {{ match_profile.name }}</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #e91e63; }
        .profile-card { border: 1px solid #ddd; margin: 15px 0; padding: 20px; border-radius: 8px; background: #fafafa; }
        .score { background: #4caf50; color: white; padding: 10px 20px; border-radius: 15px; font-weight: bold; font-size: 18px; }
        .factor { margin: 10px 0; padding: 10px; background: #f9f9f9; border-radius: 5px; }
        .factor-name { font-weight: bold; color: #333; }
        .factor-score { color: #4caf50; font-weight: bold; }
        .reasons { background: #e8f5e8; padding: 15px; border-radius: 5px; margin: 20px 0; }
        .back-btn { background: #666; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; text-decoration: none; display: inline-block; }
        .back-btn:hover { background: #555; }
    </style>
</head>
<body>
    <div class="container">
        <a href="/matches/{{ user_profile.id }}" class="back-btn">← Back to Matches</a>
        
        <h1>🔍 Detailed Match Analysis</h1>
        
        <div style="text-align: center; margin: 30px 0;">
            <div class="score">Overall Compatibility: {{ "%.0f"|format(explanation.score * 100) }}%</div>
        </div>
        
        <div class="reasons">
            <h3>Why these profiles match:</h3>
            <ul>
                {% for reason in explanation.reasons %}
                <li>{{ reason }}</li>
                {% endfor %}
            </ul>
        </div>
        
        <h3>Compatibility Breakdown:</h3>
        {% for factor, score in explanation.compatibility_factors.items() %}
        <div class="factor">
            <span class="factor-name">{{ factor.replace('_', ' ').title() }}:</span>
            <span class="factor-score">{{ "%.0f"|format(score * 100) }}%</span>
        </div>
        {% endfor %}
        
        <div class="profile-card">
            <h3>{{ user_profile.name }}</h3>
            <p><strong>Bio:</strong> {{ user_profile.bio }}</p>
            <p><strong>Interests:</strong> {{ user_profile.interests|join(", ") }}</p>
        </div>
        
        <div class="profile-card">
            <h3>{{ match_profile.name }}</h3>
            <p><strong>Bio:</strong> {{ match_profile.bio }}</p>
            <p><strong>Interests:</strong> {{ match_profile.interests|join(", ") }}</p>
        </div>
    </div>
</body>
</html>
    """
    
    # Write template files
    with open("templates/home.html", "w") as f:
        f.write(home_template)
    
    with open("templates/matches.html", "w") as f:
        f.write(matches_template)
    
    with open("templates/explanation.html", "w") as f:
        f.write(explanation_template)
    
    print("🌐 Starting web demo server...")
    print("Visit http://localhost:8001 to see the interactive demo")
    uvicorn.run(app, host="0.0.0.0", port=8001)
