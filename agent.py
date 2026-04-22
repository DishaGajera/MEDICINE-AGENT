import anthropic
import json
from tools.fda_tool import search_medicine
from tools.search_tool import search_web
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

# Define tools for Claude
tools = [
    {
        "name": "fda_medicine_search",
        "description": "Search official FDA database for medicine information like purpose, dosage, side effects and warnings",
        "input_schema": {
            "type": "object",
            "properties": {
                "medicine_name": {
                    "type": "string",
                    "description": "Name of the medicine to search"
                }
            },
            "required": ["medicine_name"]
        }
    },
    {
        "name": "web_search",
        "description": "Search web for additional medicine information",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query"
                }
            },
            "required": ["query"]
        }
    }
]

def run_agent(user_input: str) -> str:
    """Run the medicine agent"""
    
    messages = [{"role": "user", "content": user_input}]
    
    system = """You are a helpful medicine information assistant.
    When user asks about a medicine:
    1. Search FDA database first
    2. Search web for additional info if needed
    3. Return clear, organized summary with these sections:
        - 💊 What it is
        - 🎯 Purpose / Uses
        - 📏 Dosage
        - ⚠️ Side Effects
        - 🚨 Warnings
    4. Always end with:
       '⚕️ Always consult your doctor before taking any medicine.'
    """
    
    # Agentic loop
    while True:
        response = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=1024,
            system=system,
            tools=tools,
            messages=messages
        )
        
        # If Claude wants to use a tool
        if response.stop_reason == "tool_use":
            # Add Claude's response to messages
            messages.append({"role": "assistant", "content": response.content})
            
            # Process each tool call
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    tool_name = block.name
                    tool_input = block.input
                    
                    # Run the tool
                    if tool_name == "fda_medicine_search":
                        result = search_medicine(tool_input["medicine_name"])
                    elif tool_name == "web_search":
                        result = search_web(tool_input["query"])
                    
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(result)
                    })
            
            # Add tool results to messages
            messages.append({"role": "user", "content": tool_results})
        
        # If Claude is done
        elif response.stop_reason == "end_turn":
            for block in response.content:
                if hasattr(block, "text"):
                    return block.text
            break
    
    return "Sorry, I could not find information about that medicine."