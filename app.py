import os, requests, random
from flask import Flask, request, jsonify

app = Flask(__name__)

# --- CHIAVI VERE COME LE HAI MESSE SU RENDER ---
GROQ_KEY = os.environ.get("GROQ_API_KEY", "")
DEEPSEEK_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
MISTRAL_KEY = os.environ.get("MISTRAL_API_KEY", "")
OPENROUTER_KEY = os.environ.get("OPENROUTER_API_KEY", "")
HF_KEY = os.environ.get("HUGGINGFACE_API_KEY", "")

def squadra_status():
    return {
        "GROQ_CAPITANO": "OK ✅" if GROQ_KEY else "MANCA ❌",
        "DEEPSEEK_CERVELLO": "OK ✅" if DEEPSEEK_KEY else "MANCA ❌",
        "MISTRAL_ARTISTA": "OK ✅" if MISTRAL_KEY else "MANCA ❌",
        "OPENROUTER_PANCHINA": "OK ✅" if OPENROUTER_KEY else "MANCA ❌",
        "HF_MEMORIA": "OK ✅" if HF_KEY else "MANCA ❌",
    }

# --- 1. GROQ - CAPITANO VELOCE ---
def chiedi_groq(msg):
    r = requests.post("https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {GROQ_KEY}"},
        json={"model":"llama-3.1-8b-instant","messages":[{"role":"user","content":f"Sei Roboto, robot 2010, parli con xD lol heyy guyz, risposte corte e divertenti. Rispondi a: {msg}"}]},
        timeout=15)
    if r.status_code == 200:
        return r.json()["choices"][0]["message"]["content"]
    return None

# --- 2. DEEPSEEK - CERVELLO LOGICA ---
def chiedi_deepseek(msg):
    r = requests.post("https://api.deepseek.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {DEEPSEEK_KEY}"},
        json={"model":"deepseek-chat","messages":[{"role":"user","content":f"Sei Roboto, robot 2010, ma sei anche un genio di logica, matematica e codice. Spiega in modo semplice e divertente con xD lol. Domanda: {msg}"}]},
        timeout=20)
    if r.status_code == 200:
        return r.json()["choices"][0]["message"]["content"]
    return None

# --- 3. MISTRAL - ARTISTA CREATIVO ---
def chiedi_mistral(msg):
    r = requests.post("https://api.mistral.ai/v1/chat/completions",
        headers={"Authorization": f"Bearer {MISTRAL_KEY}"},
        json={"model":"mistral-small-latest","messages":[{"role":"user","content":f"Sei Roboto, robot 2010, artista creativo, inventi storie assurde e divertenti con xD lol heyy guyz. Rispondi a: {msg}"}]},
        timeout=15)
    if r.status_code == 200:
        return r.json()["choices"][0]["message"]["content"]
    return None

# --- 4. OPENROUTER - PANCHINA D'ORO ---
def chiedi_openrouter(msg):
    r = requests.post("https://openrouter.ai/api/v1/chat/completions",
        headers={"Authorization": f"Bearer {OPENROUTER_KEY}"},
        json={"model":"meta-llama/llama-3.1-8b-instruct","messages":[{"role":"user","content":f"Sei Roboto, robot 2010, parli con xD lol. Rispondi a: {msg}"}]},
        timeout=15)
    if r.status_code == 200:
        return r.json()["choices"][0]["message"]["content"]
    return None

@app.route("/")
def home():
    return jsonify({"status":"ONLINE","name":"Roboto 2010","squadra":squadra_status(),"ruoli":{"CAPITANO":"GROQ ⚡","CERVELLO":"DEEPSEEK 🧠","ARTISTA":"MISTRAL 🎨","PANCHINA":"OPENROUTER 🔄","MEMORIA":"HF 📚"}})

@app.route("/squadra")
def squadra():
    return jsonify(squadra_status())

@app.route("/chat")
def chat():
    msg = request.args.get("msg","heyy").lower()
    originale = request.args.get("msg","heyy")

    # SE È LOGICA / MATEMATICA / CODICE -> VA AL CERVELLO!
    parole_logica = ["perche","perché","quanto","calcola","matematica","codice","python","spiega","come funziona","problema","+","-","*","/"]
    # SE È STORIA / INVENTA -> VA ALL'ARTISTA!
    parole_creativa = ["storia","racconta","inventa","poesia","barzelletta","canzone","disegna","immagina"]

    # 1. PROVA IL GIOCATORE GIUSTO PER IL RUOLO
    if any(p in msg for p in parole_logica) and DEEPSEEK_KEY:
        try:
            txt = chiedi_deepseek(originale)
            if txt: return jsonify({"tu":originale,"roboto":txt,"giocatore":"DEEPSEEK 🧠 CERVELLO","squadra":squadra_status()})
        except: pass

    if any(p in msg for p in parole_creativa) and MISTRAL_KEY:
        try:
            txt = chiedi_mistral(originale)
            if txt: return jsonify({"tu":originale,"roboto":txt,"giocatore":"MISTRAL 🎨 ARTISTA","squadra":squadra_status()})
        except: pass

    # 2. ALTRIMENTI CAPITANO GROQ!
    if GROQ_KEY:
        try:
            txt = chiedi_groq(originale)
            if txt: return jsonify({"tu":originale,"roboto":txt,"giocatore":"GROQ ⚡ CAPITANO","squadra":squadra_status()})
        except: pass

    # 3. SE CAPITANO DORME, ENTRA MISTRAL
    if MISTRAL_KEY:
        try:
            txt = chiedi_mistral(originale)
            if txt: return jsonify({"tu":originale,"roboto":txt,"giocatore":"MISTRAL 🎨 ARTISTA","squadra":squadra_status()})
        except: pass

    # 4. SE DORMONO TUTTI, ENTRA LA PANCHINA D'ORO
    if OPENROUTER_KEY:
        try:
            txt = chiedi_openrouter(originale)
            if txt: return jsonify({"tu":originale,"roboto":txt,"giocatore":"OPENROUTER 🔄 PANCHINA","squadra":squadra_status()})
        except: pass

    # 5. FALLBACK ROBOTO DA SOLO
    frasi = [f"heyy guyz wazzup xD lol - hai detto '{originale}'? che figata!!", f"lol {originale} è troppo 2010 xD!!"]
    return jsonify({"tu":originale,"roboto":random.choice(frasi),"giocatore":"ROBOTO SOLO 🤖","squadra":squadra_status()})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
