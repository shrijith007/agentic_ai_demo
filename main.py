# main.py
from agent import run_agent   # ← Correct import

if __name__ == "__main__":
    print("🤖 Welcome to Agentic AI Demo - Research Assistant Agent!")
    print("Type 'exit' or 'quit' to stop.\n")
    
    history = []
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit', 'bye']:
            print("👋 Goodbye!")
            break
        
        if user_input.strip() == "":
            continue
            
        print("\nThinking...")
        answer, history = run_agent(user_input, history)
        print(f"\nAgent: {answer}\n")