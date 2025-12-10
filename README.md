# Weekend Wizard 🧙‍♂️

A friendly CLI agent that helps you plan the perfect weekend! Built with MCP (Model Context Protocol), free APIs, and local LLM.

## What it does

Weekend Wizard is a complete AI agent that can:
- 🌤️ Get current weather for any location
- 📚 Suggest books based on your interests  
- 😄 Tell you a clean joke
- 🐕 Share a random dog photo link
- 🧠 Ask you a trivia question (optional)

The agent intelligently decides which tools to call based on your request and provides a personalized weekend plan.

## Architecture

```
User <--> Agent (LLM + ReAct loop)
             |
             v
       MCP Client (stdio)
             |
             v
   MCP Tools Server (Python)
   |   |    |     |
   |   |    |     +-- dog photo (Dog CEO)
   |   |    +-------- jokes (JokeAPI)
   |   +------------- books (Open Library)
   +----------------- weather (Open-Meteo)
       (optional) trivia (Open Trivia)
```

## Quick Start

### Prerequisites
- Python 3.10+
- [Ollama](https://ollama.com) installed

### Setup

1. **Create virtual environment**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux  
   source .venv/bin/activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Ollama model**
   ```bash
   ollama pull mistral:7b
   ```

### Run the Agent

```bash
python agent_fun.py
```

## Example Usage

```
You: Plan a cozy Saturday in NYC with a sci-fi theme

Agent: Perfect! Here's your cozy sci-fi Saturday in NYC:

🌤️ Weather: Currently 18°C with light winds - great for indoor activities!

📚 Sci-Fi Book Recommendations:
- "Dune" by Frank Herbert (1965)
- "Foundation" by Isaac Asimov (1951)
- "Neuromancer" by William Gibson (1984)

😄 Here's a joke to start your day: Why don't scientists trust atoms? Because they make up everything!

🐕 And here's a cute dog to brighten your mood: https://images.dog.ceo/breeds/hound-afghan/n02088094_1007.jpg

Have an amazing sci-fi Saturday! 🚀
```

## How It Works

### ReAct Loop
The agent uses a ReAct (Reasoning + Acting) pattern:
1. **Perceive** - Reads your request
2. **Decide** - Determines which tools to call
3. **Act** - Calls MCP tools to get real data
4. **Observe** - Processes tool results
5. **Repeat** - Until it has enough info to respond

### MCP Tools
All tools are exposed via Model Context Protocol:
- `city_to_coords(city)` - Convert city name to coordinates
- `get_weather(lat, lon)` - Open-Meteo weather API
- `book_recs(topic, limit)` - Open Library search (uses preferences)
- `set_preferences(genres)` - Save favorite book genres
- `get_preferences()` - Load saved preferences
- `random_joke()` - JokeAPI (safe mode)
- `random_dog()` - Dog CEO API
- `trivia()` - Open Trivia Database

### Reflection
The agent performs one-shot reflection to catch mistakes before responding.

## Files

- `server_fun.py` - MCP tools server (exposes all APIs)
- `agent_fun.py` - Agent client (LLM loop + tool calls)
- `test_prompts.md` - Test prompts and verification guide
- `user_prefs.json` - Auto-generated user preferences file
- `README.md` - This file

## Testing Tools (Optional)

Test individual tools with MCP Inspector:
```bash
npx @modelcontextprotocol/inspector
```
Add a STDIO connection: `python server_fun.py`

## Customization

### Add New Tools
1. Add a new function to `server_fun.py` with `@mcp.tool()` decorator
2. The agent will automatically discover and use it

### Change LLM Model
Modify the `model` parameter in `llm_json()` function:
```python
resp = chat(model="llama2:7b", messages=messages, options=MODEL_PARAMS)
```

### Adjust Model Parameters
Experiment with different settings in `agent_fun.py`:
```python
MODEL_PARAMS = {
    "temperature": 0.3,  # 0.0-1.0: creativity level
    "top_p": 0.9,       # 0.0-1.0: nucleus sampling
    "top_k": 40,        # number of top tokens
}
```

### Set User Preferences
```
You: Set my favorite genres to science fiction, fantasy, mystery
```
Preferences are saved in `user_prefs.json` and used for personalized book recommendations.

### Adjust Agent Behavior
Modify the `SYSTEM` prompt in `agent_fun.py` to change personality or instructions.

## Troubleshooting

**Ollama not found**: Make sure Ollama is installed and `ollama serve` is running

**Model not found**: Run `ollama pull mistral:7b` to download the model

**API timeouts**: All APIs have 20-second timeouts. Check your internet connection.

**JSON parsing errors**: The agent has fallback logic to fix malformed JSON responses.

## Learning Goals Achieved

✅ Understand agentic loops (perceive → decide → act → observe → repeat)  
✅ Expose tools via MCP and invoke them from a client  
✅ Implement minimal ReAct prompt style with reflection  
✅ Work with free public APIs and HTTP error handling  
✅ Run everything locally with no API keys required  

## License

MIT License - feel free to modify and extend!

---

*Built as a capstone project demonstrating MCP, local LLMs, and agentic AI patterns.*