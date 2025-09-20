# Queer Dating App Matching System - Project Overview

## 🎯 What This Is

A **lean matching system** for queer dating apps that demonstrates how to find high-quality matches using vector search and scoring, without requiring extensive ML training data.

## 🚀 Key Features

### ✅ What's Built
- **Vector-based matching** using sentence transformers for semantic similarity
- **Queer-specific compatibility** handling diverse gender identities and orientations
- **Quality filtering** that only shows matches above a configurable threshold
- **Detailed explanations** for why profiles match well
- **Fast and lightweight** - no ML training required, works immediately
- **Multiple demo interfaces** - CLI, web, and API

### 🎨 Queer-Specific Design
- **Gender Identity Support**: Non-binary, genderfluid, agender, two-spirit, etc.
- **Sexual Orientation Matching**: Lesbian, gay, bisexual, pansexual, asexual, queer, etc.
- **Relationship Type Compatibility**: Monogamous, polyamorous, open, casual
- **Pronoun Preferences**: Included in matching considerations
- **Dealbreaker Respect**: Honors user boundaries and preferences

## 🏗️ Architecture

```
User Profile → Vector Embedding → Compatibility Filters → Scoring → Quality Control → Matches
```

### Core Components

1. **`models.py`** - User profile data model with queer-specific attributes
2. **`vector_embeddings.py`** - Converts profiles to semantic vectors using sentence transformers
3. **`filters.py`** - Basic compatibility checks (age, gender, orientation, relationship type)
4. **`scoring.py`** - Combines vector similarity with compatibility scores
5. **`matching_engine.py`** - Main orchestrator that finds high-quality matches

## 🎮 How to Demo

### Quick Start
```bash
# Run the command line demo
python demo.py

# Or run the interactive web demo
python web_demo.py
# Then visit http://localhost:8001

# Or test the API
python api.py
# Then run python test_api.py in another terminal
```

### What You'll See
- **Sample profiles** with diverse queer identities and orientations
- **High-quality matches** with detailed explanations
- **Compatibility scores** showing why profiles match
- **Quality control** - only matches above 60% compatibility are shown

## 🧠 Why This Approach?

### Vector Search + Scoring vs Full ML
- **Faster to market**: No training data required
- **Transparent**: Users understand why they match
- **Tunable**: Easy to adjust weights based on feedback
- **Scalable**: Works well with small user bases initially

### Quality Over Quantity
- **High threshold**: Only shows matches above 60% compatibility
- **Curated experience**: Users see fewer, better matches
- **No swiping fatigue**: Quality matches reduce endless scrolling
- **Queer-focused**: Designed specifically for LGBTQ+ community needs

## 📊 Sample Results

The demo shows matches like:
- **Alex (non-binary, pansexual)** matches with **Taylor (woman, lesbian)** at 85% compatibility
- **Jordan (woman, lesbian)** matches with **Taylor** at 81% compatibility
- **Riley (non-binary, bisexual)** matches with **Alex** at 81% compatibility

Each match includes detailed explanations:
- "Compatible interests and lifestyle"
- "Very close in age"
- "Perfect gender and orientation match"
- "Share 3 interests"

## 🔧 Configuration

### Matching Thresholds
```python
engine = MatchingEngine(
    min_match_score=0.6,  # Only show 60%+ compatibility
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

## 🚀 Future Enhancements

When you have more user data, consider adding:

1. **ML Layer**: Train models on user interaction data
2. **Behavioral Scoring**: Include swipe patterns and messaging data
3. **Dynamic Weights**: Adjust scoring based on user feedback
4. **A/B Testing**: Test different matching algorithms
5. **Real-time Updates**: Update matches as profiles change
6. **Location Matching**: Add geographic compatibility
7. **Interest Evolution**: Learn from user behavior over time

## 💡 Key Insights

### For Your Team
- **Demonstrates technical capability** without requiring massive datasets
- **Shows understanding** of queer dating app needs
- **Proves the approach** can work at scale
- **Provides foundation** for future ML enhancements

### For Users
- **Quality over quantity** - fewer, better matches
- **Transparent matching** - understand why you match
- **Queer-specific** - designed for diverse identities
- **Respectful** - honors boundaries and preferences

## 🎯 Next Steps

1. **Share with team** - Use the demos to show the approach
2. **Gather feedback** - Test with potential users
3. **Iterate on weights** - Adjust scoring based on feedback
4. **Add features** - Location, real-time updates, etc.
5. **Scale up** - Add ML layer when you have interaction data

This system gives you a solid foundation to build a queer dating app that prioritizes quality matches and user experience over generic swiping mechanics.
