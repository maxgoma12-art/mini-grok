from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)
MEMORY_FILE = "grok_memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, 'r') as f:
            return json.load(f)
    return {"history": [], "user_name": "Friend"}

def save_memory(data):
    with open(MEMORY_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def think(prompt, memory):
    user = memory.get("user_name", "Friend")
    
    # Simple responses (like Mini-Grok)
    if any(g in prompt.lower() for g in ["hi", "hello", "hey"]):
        return f"**Hey {user}!** How can I help you today?"
    
    if "time" in prompt.lower():
        from datetime import datetime
        now = datetime.now().strftime("%H:%M")
        return f"**Current time:** {now}"
    
    if "date" in prompt.lower():
        from datetime import date
        today = date.today().strftime('%B %d, %Y')
        return f"**Today's date:** {today}"
    
    if prompt.lower().startswith("save "):
        filename = prompt[5:].strip()
        with open(filename, 'w') as f:
            f.write(f"Saved by Mini-Grok")
        return f"**Saved file:** `{filename}`"
    
    if prompt.lower().startswith("search "):
        query = prompt[7:].strip()
        return f"**Searching:** `{query}` (Imagine browser opens!)"
    
    if "my name is" in prompt.lower():
        name = prompt.lower().split("my name is")[-1].strip().capitalize()
        memory["user_name"] = name
        save_memory(memory)
        return f"**Got it, {name}!** I'll remember you."
    
    responses = [
        f"**Got it, {user}!** Your question: *{prompt}* I'm thinking... Ask me to save files or search!",
        f"**Interesting!** *{prompt}* I'm Mini-Grok — I can chat, save files, or search web.",
        f"**Boom!** > {prompt}\nTry: 'save note.txt' or 'search Python tutorials'"
    ]
    return random.choice(responses)

@app.route("/")
def home():
    return render_template('index.html')

@app.route("/chat", methods=['POST'])
def chat():
    data = request.json
    prompt = data.get('prompt', '')
    memory = load_memory()
    response = think(prompt, memory)
    memory["history"].append({"user": prompt, "grok": response})
    save_memory(memory)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
