import requests

def web_search(query: str) -> str:
    """Search the web using DuckDuckGo (no API key needed)"""
    try:
        url = f"https://api.duckduckgo.com/?q={query}&format=json"
        response = requests.get(url, timeout=10)
        data = response.json()
        
        abstract = data.get('Abstract', 'No abstract found.')
        related = data.get('RelatedTopics', [])[:3]
        
        result = f"Abstract: {abstract}\n\nRelated Topics:\n"
        for topic in related:
            if 'Text' in topic:
                result += f"- {topic['Text']}\n"
        return result.strip()
    except Exception as e:
        return f"Search failed: {str(e)}"


def calculator(expression: str) -> str:
    """Perform safe mathematical calculations"""
    try:
        # Safe evaluation
        allowed_names = {"__builtins__": {}}
        result = eval(expression, allowed_names, {})
        return str(result)
    except Exception as e:
        return f"Calculation error: {str(e)}"


def save_note(filename: str, content: str) -> str:
    """Save research notes to a file"""
    try:
        # Ensure notes folder exists
        import os
        os.makedirs("notes", exist_ok=True)
        
        filepath = f"notes/{filename}"
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        return f"✅ Note successfully saved to: {filepath}"
    except Exception as e:
        return f"❌ Error saving note: {str(e)}"


# Tool definitions for LLM
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the internet for up-to-date information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "The search query"}
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Perform mathematical calculations. Example: 15*23+100",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {"type": "string"}
                },
                "required": ["expression"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "save_note",
            "description": "Save important information or research notes to a file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {"type": "string", "description": "Name of the file (e.g. ai_summary.txt)"},
                    "content": {"type": "string", "description": "The content to save"}
                },
                "required": ["filename", "content"]
            }
        }
    }
]

# Map tool names to functions
TOOL_MAP = {
    "web_search": web_search,
    "calculator": calculator,
    "save_note": save_note
}