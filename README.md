# Queer Dating App Matching System

A lean matching system for queer dating apps that uses vector search and scoring to find high-quality matches without requiring extensive ML training data.

## Features

- **Vector-based matching**: Uses sentence transformers to understand semantic similarity between profiles
- **Queer-specific compatibility**: Handles gender identity, sexual orientation, and relationship type matching
- **Quality filtering**: Only shows matches above a configurable threshold
- **Detailed explanations**: Provides reasons why profiles match well
- **Fast and lightweight**: No ML training required, works immediately with small datasets

## Architecture

### Core Components

1. **User Profiles** (`models.py`): Comprehensive profile model with queer-specific attributes
2. **Vector Embeddings** (`vector_embeddings.py`): Converts profiles to semantic vectors
3. **Compatibility Filters** (`filters.py`): Basic compatibility checks (age, gender, orientation, etc.)
4. **Scoring Algorithm** (`scoring.py`): Combines vector similarity with compatibility scores
5. **Matching Engine** (`matching_engine.py`): Main orchestrator that finds high-quality matches

### Matching Flow

1. **Profile Creation**: User creates profile with interests, preferences, and dealbreakers
2. **Vector Embedding**: Profile text is converted to semantic vector
3. **Compatibility Filtering**: Basic filters ensure fundamental compatibility
4. **Scoring**: Vector similarity + compatibility factors = final match score
5. **Quality Control**: Only matches above threshold are shown to user

## Quick Start

### Installation

```bash
pip install -r requirements.txt
```

### Run Demo

```bash
python demo.py
```

This will show you how the matching system works with sample profiles.

### Run API Server

```bash
python api.py
```

The API will be available at `http://localhost:8000`

### API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation.

## Key Design Decisions

### Why Vector Search + Scoring vs Full ML?

- **Faster to market**: No training data required
- **Transparent**: Users can understand why they match
- **Tunable**: Easy to adjust weights based on user feedback
- **Scalable**: Works well with small user bases initially

### Queer-Specific Considerations

- **Gender Identity**: Supports non-binary, genderfluid, and other identities
- **Sexual Orientation**: Handles complex orientation matching
- **Relationship Types**: Monogamous, polyamorous, casual, etc.
- **Dealbreakers**: Respects user boundaries and preferences
- **Pronouns**: Includes pronoun preferences in matching

### Quality Control

- **Minimum Score Threshold**: Only shows high-quality matches
- **Compatibility Filters**: Ensures basic compatibility before scoring
- **Limited Results**: Prevents overwhelming users with too many options
- **Detailed Explanations**: Helps users understand match quality

## Configuration

### Matching Engine Settings

```python
engine = MatchingEngine(
    min_match_score=0.6,  # Only show matches above 60% compatibility
    max_matches=10        # Maximum matches per user
)
```

### Scoring Weights

```python
weights = {
    'vector_similarity': 0.4,      # Semantic similarity
    'age_compatibility': 0.15,     # Age preference matching
    'gender_orientation': 0.2,     # Gender/sexual orientation
    'relationship_type': 0.15,     # Relationship goals
    'dealbreakers': 0.1            # Absence of dealbreakers
}
```

## Future Enhancements

When you have more user data, consider adding:

1. **ML Layer**: Train models on user interaction data
2. **Behavioral Scoring**: Include swipe patterns and messaging data
3. **Dynamic Weights**: Adjust scoring based on user feedback
4. **A/B Testing**: Test different matching algorithms
5. **Real-time Updates**: Update matches as profiles change

## Sample Usage

```python
from matching_engine import MatchingEngine
from models import UserProfile, GenderIdentity, SexualOrientation

# Create engine
engine = MatchingEngine()

# Add user profile
profile = UserProfile(
    id="user_1",
    name="Alex",
    age=25,
    bio="Artist and activist...",
    gender_identity=GenderIdentity.NON_BINARY,
    sexual_orientation=SexualOrientation.PANSEXUAL,
    # ... other fields
)

engine.add_user_profile(profile)

# Find matches
matches = engine.find_matches("user_1")
print(f"Found {len(matches.matches)} high-quality matches")
```

## Contributing

This is a demo system to showcase the matching approach. For production use, consider:

- Adding database persistence
- Implementing user authentication
- Adding more sophisticated filtering
- Including location-based matching
- Adding real-time notifications
