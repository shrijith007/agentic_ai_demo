from openai import OpenAI
import json
import os
from dotenv import load_dotenv
from tools import TOOLS, TOOL_MAP

load_dotenv()

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY")
)

SYSTEM_PROMPT = """
You are a helpful and intelligent Research Assistant Agent.
Always think step by step and use tools when necessary.

Use this exact format:

Thought: What I need to do...
Action: tool_name with parameters
Observation: Result from tool
... (repeat if needed)
Final Answer: Clear answer to the user
"""

def run_agent(query: str, history=None):
    if history is None:
        history = []
    
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        *history,
        {"role": "user", "content": query}
    ]
    
    max_steps = 6
    for step in range(max_steps):
        try:
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",   # ← Updated model
                messages=messages,
                tools=TOOLS,
                tool_choice="auto",
                temperature=0.7
            )
            
            msg = response.choices[0].message
            messages.append({"role": "assistant", "content": msg.content or ""})
            
            # If no tool call → Final Answer
            if not msg.tool_calls:
                return msg.content, messages
            
            # Execute tool calls
            for tool_call in msg.tool_calls:
                tool_name = tool_call.function.name
                args = json.loads(tool_call.function.arguments)
                
                print(f"\n🔧 Tool Used: {tool_name} | Args: {args}")
                
                tool_func = TOOL_MAP.get(tool_name)
                if tool_func:
                    result = tool_func(**args)
                    print(f"📊 Observation: {result[:300]}...\n")
                    
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": str(result)
                    })
        except Exception as e:
            return f"Error: {str(e)}", messages
    
    return "I couldn't complete the request in time.", messages