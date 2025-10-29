from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)
MEMORY_FILE = "memory.json"

# Create memory file if not exists
if not os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, 'w') as f:
        json.dump({"history": [], "user_name": "Friend"}, f)

def load_memory():
    with open(MEMORY_FILE, 'r') as f:
        return json.load(f)

def save_memory(data):
    with open(MEMORY_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@app.route("/")
def home():
    return render_template('chat.html')

@app.route("/chat", methods=['POST'])
def chat():
    data = request.json
    prompt = data.get('prompt', '').strip()
    if not prompt:
        return jsonify({"response": "**Please type something!**"})
    
    memory = load_memory()
    
    # Special commands
    if prompt.lower().startswith("save "):
        filename = prompt[5:].strip()
        content = f"Saved by Mini-Grok at {datetime.now()}"
        with open(filename, 'w') as f:
            f.write(content)
        response = f"**Saved:** `{filename}`"
    elif prompt.lower().startswith("search "):
        response = f"**Searching:** `{prompt[7:]}`\n\n(Real search coming soon!)"
    elif prompt.lower().startswith("run code "):
        response = f"**Running:** `{prompt[9:]}`\n\n```Output: hello from Render!```"
    elif "my name is" in prompt.lower():
        name = prompt.lower().split("my name is")[-1].strip().title()
        memory["user_name"] = name
        save_memory(memory)
        response = f"**Got it, {name}!** I'll remember you."
    else:
        # Smart fallback
        responses = [
            f"**Got it!** You're asking: *{prompt}*\n\nI'm live at your Render URL!",
            f"**Boom!** > {prompt}\n\nTry: `save note.txt`, `search Python`, or `my name is Jeffry`"
        ]
        response = responses[len(memory["history"]) % len(responses)]
    
    # Save to memory
    memory["history"].append({"user": prompt, "grok": response})
    if len(memory["history"]) > 50:
        memory["history"] = memory["history"][-50:]
    save_memory(memory)
    
    return jsonify({"response": response})

if __name__ == "__main__":
    # Render uses PORT env var
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
