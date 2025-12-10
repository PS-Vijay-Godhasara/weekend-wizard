# Test Prompts for Weekend Wizard 🧙♂️

## Basic Functionality Tests

### 1. City Geocoding Test
```
You: What are the coordinates for Tokyo?
Expected: Should use city_to_coords tool and return latitude/longitude for Tokyo
```

### 2. Weather with City Name
```
You: What's the weather like in London?
Expected: Should convert London to coordinates, then get weather
```

### 3. Preferences Setup
```
You: Set my favorite genres to science fiction, fantasy, and mystery
Expected: Should use set_preferences tool to save genres
```

### 4. Personalized Book Recommendations
```
You: Recommend some books about space exploration
Expected: Should use saved preferences to enhance recommendations with sci-fi/fantasy
```

### 5. Full Weekend Plan with City
```
You: Plan a weekend in Paris with a romantic theme
Expected: Should get Paris coordinates, weather, romantic books, joke, and dog photo
```

## Model Parameter Testing

### Temperature Experiments
Try changing `MODEL_PARAMS["temperature"]` in agent_fun.py:

- **0.1** (very focused): `Plan a weekend in Rome`
- **0.5** (balanced): `Plan a weekend in Rome` 
- **0.9** (creative): `Plan a weekend in Rome`

Compare how creative vs. focused the responses are.

### Top-P Experiments
Try changing `MODEL_PARAMS["top_p"]`:

- **0.5** (focused): `Tell me about weekend activities`
- **0.9** (diverse): `Tell me about weekend activities`

### Combined Parameters Test
```
# Conservative (focused, predictable)
MODEL_PARAMS = {"temperature": 0.2, "top_p": 0.7, "top_k": 20}

# Creative (diverse, surprising)  
MODEL_PARAMS = {"temperature": 0.8, "top_p": 0.95, "top_k": 60}

# Balanced (good mix)
MODEL_PARAMS = {"temperature": 0.4, "top_p": 0.85, "top_k": 40}
```

## Advanced Workflow Tests

### 6. Multi-Step Planning
```
You: I'm in New York and want a cozy indoor weekend because of bad weather. I love mystery novels and need something relaxing.
Expected: Should check NYC weather, get mystery book recommendations using preferences, add joke and dog photo
```

### 7. Preference Management
```
You: What are my current preferences?
Expected: Should use get_preferences tool

You: Update my genres to include horror and romance
Expected: Should update preferences with new genres
```

### 8. Error Handling
```
You: What's the weather in Atlantis?
Expected: Should handle city not found gracefully

You: Get weather for coordinates 999, 999
Expected: Should handle invalid coordinates
```

## Verification Checklist

✅ **Geocoding**: Can convert city names to coordinates  
✅ **Weather**: Works with both coordinates and city names  
✅ **Preferences**: Can save and load user favorite genres  
✅ **Enhanced Recommendations**: Uses preferences in book searches  
✅ **Model Parameters**: Different settings produce different response styles  
✅ **Error Handling**: Gracefully handles invalid inputs  
✅ **Multi-tool Coordination**: Combines multiple tools intelligently  

## Expected Behavior Changes

### With Lower Temperature (0.1-0.3):
- More predictable tool selection
- Consistent response format
- Less creative language

### With Higher Temperature (0.7-0.9):
- More varied tool combinations
- Creative response phrasing
- Occasional unexpected tool choices

### With Preferences:
- Book recommendations should include preferred genres
- Should mention using saved preferences in responses
- Recommendations become more personalized over time