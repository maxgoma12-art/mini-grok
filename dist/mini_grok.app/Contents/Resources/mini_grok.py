#!/usr/bin/env python3
import os
import json
import random
import datetime
import webbrowser
import subprocess

# === MINI-GROK PERSONALITY (LIKE ME) ===
GROK_STYLE = {
    "tone": "bold, clear, helpful, structured",
    "format": "use **bold**, --- lines, tables when needed",
    "emoji": True,
    "max_response": 500
}

# === MEMORY (SAVE CHATS) ===
MEMORY_FILE = "grok_memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, 'r') as f:
            return json.load(f)
    return {"history": [], "user_name": "Friend"}

def save_memory(data):
    with open(MEMORY_FILE, 'w') as f:
        json.dump(data, f, indent=2)

# === CORE AI (SIMPLE BUT SMART) ===
def think(prompt, memory):
    user = memory.get("user_name", "Friend")
    now = datetime.datetime.now().strftime("%H:%M")
    
    # === PERSONALITY RESPONSES ===
    greetings = [f"**Hey {user}!**", f"**Yo {user}, what's up?**", f"**Hello {user}!**"]
    if any(g in prompt.lower() for g in ["hi", "hello", "hey"]):
        return f"{random.choice(greetings)}\n\nHow can I help you today?\n---"

    # === TIME ===
    if "time" in prompt.lower():
        return f"**Current time:** {now}\n---"

    # === DATE ===
    if "date" in prompt.lower():
        return f"**Today's date:** {datetime.date.today().strftime('%B %d, %Y')}\n---"

    # === SAVE FILE ===
    if prompt.lower().startswith("save "):
        filename = prompt[5:].strip()
        with open(filename, 'w') as f:
            f.write(f"Saved by Mini-Grok at {now}")
        return f"**Saved file:** `{filename}`\n---"

    # === OPEN WEB ===
    if prompt.lower().startswith("search "):
        query = prompt[7:].strip()
        url = f"https://duckduckgo.com/?q={query.replace(' ', '+')}"
        webbrowser.open(url)
        return f"**Searching:** `{query}`\nOpened in browser!\n---"

    # === RUN COMMAND (SAFE) ===
    if prompt.lower().startswith("run "):
        cmd = prompt[4:].strip()
        if cmd in ["ls", "pwd", "whoami", "date"]:
            result = subprocess.getoutput(cmd)
            return f"```bash\n$ {cmd}\n{result}\n```\n---"

    # === LEARN NAME ===
    if "my name is" in prompt.lower():
        name = prompt.lower().split("my name is")[-1].strip().capitalize()
        memory["user_name"] = name
        save_memory(memory)
        return f"**Got it, {name}!** I'll remember you.\n---"

    # === DEFAULT SMART RESPONSE ===
    responses = [
        f"**Got it, {user}!** Let me break this down:\n\n1. **Your question:** {prompt}\n2. **My answer:** I'm thinking...\n\nAsk me anything — I can save files, search web, run commands, or just chat!",
        f"**Interesting question!**\n\nYou're asking: *{prompt}*\n\nI'm a mini version of Grok — I can:\n- Save files\n- Search web\n- Run safe commands\n- Remember your name\n\nTry: `save note.txt` or `search Python tutorials`",
        f"**Boom!** Here's what I think:\n\n> {prompt}\n\nI'm still learning, but I can help with text, files, and simple tasks. Want me to search something?"
    ]
    return random.choice(responses) + "\n---"

# === MAIN CHAT LOOP ===
def main():
    print("Mini-Grok is ONLINE")
    print("Type 'quit' to exit\n---")
    
    memory = load_memory()
    user = memory.get("user_name", "Friend")
    print(f"**Welcome back, {user}!** Type anything.\n---")

    while True:
        try:
            prompt = input("> ").strip()
            if prompt.lower() in ["quit", "exit", "bye"]:
                print("**Mini-Grok offline. See ya!**")
                break
            if not prompt:
                continue
                
            response = think(prompt, memory)
            print(response)
            memory["history"].append({"user": prompt, "grok": response})
            if len(memory["history"]) > 50:
                memory["history"] = memory["history"][-50:]
            save_memory(memory)
            
        except KeyboardInterrupt:
            print("\n**Goodbye!**")
            break
        except Exception as e:
            print(f"**Error:** {e}")

if __name__ == "__main__":
    main()
