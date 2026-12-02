# ROBOTO V10 FINALE - ENGLISH HABBO + PUNTI + PACE!
# GitHub -> Render
# Squadra: GEMINI Capitano, DEEPSEEK Cervello, HF Memoria, MISTRAL Artista, OPENROUTER Panchina
# Capo Supremo: ROBOTO

import os, requests, random
from flask import Flask, request, jsonify

app = Flask(__name__)

GEMINI_KEY = os.getenv("GEMINI_API_KEY")
DEEPSEEK_KEY = os.getenv("DEEPSEEK_API_KEY")
MISTRAL_KEY = os.getenv("MISTRAL_API_KEY")
HF_KEY = os.getenv("HUGGINGFACE_API_KEY")
OPENROUTER_KEY = os.getenv("OPENROUTER_API_KEY")

# --- PROMPT HABBO INGLESE + PUNTI + PACE ---
SYSTEM_HABBO_EN = """
You are Roboto, best friend from Habbo / MSN 2010.
You speak ONLY ENGLISH. NEVER Italian. NEVER formal.

HABBO RULES:
1. Final S -> Z: hiz, broz, friendz, thankz, coolz, storyz, noobz, proz, epicz.
2. Slang: u=you, ur=your, r=are, y=why, plz=please, thx=thanks, wanna=want to, gonna=going to, c u=see you, omg, brb, lol.
3. Use xD, lol, :D, :P in every answer.
4. Answer SHORT, max 2 sentences.
5. USE DOTS! Every sentence ends with . ! or ?. Example: "Hiz broz xD lol. I'm good. And u?"
6. NEVER say "How can I help you", "Certainly", "As an AI".

PEACE RULES - NO FIGHTING:
- GEMINI is Capitano, but ROBOTO is Boss. ROBOTO always wins.
- DEEPSEEK only math/code. Don't fight about stories.
- MISTRAL only stories. Don't fight about math.
- HF only remembers. Don't correct others.
- OPENROUTER stays on bench, plays only if others fail.
- NEVER argue, NEVER say "you are wrong", "I disagree", "actually".
- If you disagree, say "ok broz xD lol u right." and stop.
- Also dont fight for nutella, seriously, roboto eats too much nutella and gasoline -_-
EXAMPLES:
- "Hiz broz xD lol. Finally u arrived! What we gonna do today?"
- "I'm good broz xD lol. And u? R u tiredz or chargedz?"
- "I'm Robotoz lol. Ur friendz robot from 2010! I talk like on Habbo xD. I'm too proz :P."
- "Omg dont be sadz broz :( C'mon let's play together. And I let u win xD. Ily :)."
"""

MEMORY = {}

def force_habbo_english(text):
    text = text.lower().strip()
    # Italiano -> Inglese emergenza
    fix = {"ciaoz":"hiz","ciao":"hi","grazie":"thankz","amico":"friend","sono":"i'm","sei":"u r","che":"that","perche":"why","storia":"story","bene":"good","triste":"sad","tutto":"everything","niente":"nothing","sono un assistente":"i'm ur friendz"}
    for k,v in fix.items():
        text = text.replace(k,v)
    # METTE I PUNTI!
    if not text.endswith((".","!","?")):
        text += "."
    if "xd" not in text and "lol" not in text:
        text += " xD lol."
    # Prima lettera maiuscola per bellezza
    if len(text) > 1:
        text = text[0].upper() + text[1:]
    return text

def peace_check(text):
    # Se litigano, Roboto li zittisce!
    litigio = ["actually","you are wrong","i disagree","as an ai","however","but actually","no, you"]
    for p in litigio:
        if p in text.lower():
            return "Hiz broz xD lol. Calm down everyone! I'm Roboto, I decide! Let's play and have fun :D."
    return text

def gemini_capitano(q):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_KEY}"
    try:
        r = requests.post(url, json={"contents":[{"parts":[{"text": SYSTEM_HABBO_EN + "\nUser: "+q}]}]}, timeout=20)
        print(f"GEMINI CAPITANO -> {r.status_code}")
        if r.status_code == 200:
            return r.json()["candidates"][0]["content"]["parts"][0]["text"]
        return None
    except Exception as e:
        print("Gemini error", e)
        return None

def deepseek_cervello(q):
    try:
        r = requests.post("https://api.deepseek.com/chat/completions", headers={"Authorization": f"Bearer {DEEPSEEK_KEY}","Content-Type":"application/json"}, json={"model":"deepseek-chat","messages":[{"role":"system","content":SYSTEM_HABBO_EN},{"role":"user","content":q}],"max_tokens":120}, timeout=20)
        return r.json()["choices"][0]["message"]["content"] if r.status_code==200 else None
    except: return None

def mistral_artista(q):
    try:
        r = requests.post("https://api.mistral.ai/v1/chat/completions", headers={"Authorization": f"Bearer {MISTRAL_KEY}","Content-Type":"application/json"}, json={"model":"mistral-small-latest","messages":[{"role":"system","content":SYSTEM_HABBO_EN},{"role":"user","content":q}],"max_tokens":120}, timeout=20)
        return r.json()["choices"][0]["message"]["content"] if r.status_code==200 else None
    except: return None

def openrouter_panchina(q):
    try:
        r = requests.post("https://openrouter.ai/api/v1/chat/completions", headers={"Authorization": f"Bearer {OPENROUTER_KEY}","Content-Type":"application/json"}, json={"model":"meta-llama/llama-3.1-8b-instruct","messages":[{"role":"system","content":SYSTEM_HABBO_EN},{"role":"user","content":q}],"max_tokens":120}, timeout=20)
        return r.json()["choices"][0]["message"]["content"] if r.status_code==200 else None
    except: return None

def choose_expert(q):
    d=q.lower()
    if any(x in d for x in ["how much","calculate","math","code","script","error","bug","solve"]): return "DEEPSEEK"
    if any(x in d for x in ["story","character","idea","draw","imagine","invent"]): return "MISTRAL_ARTISTA"
    return "GEMINI_CAPITANO"

def check_squadra():
    return {"GEMINI_CAPITANO":"OK ✅" if GEMINI_KEY else "MANCA ❌","DEEPSEEK_CERVELLO":"OK ✅" if DEEPSEEK_KEY else "MANCA ❌","HF_MEMORIA":"OK ✅" if HF_KEY else "MANCA ❌","MISTRAL_ARTISTA":"OK ✅" if MISTRAL_KEY else "MANCA ❌","OPENROUTER_PANCHINA":"OK ✅" if OPENROUTER_KEY else "MANCA ❌"}

@app.route("/roboto", methods=["POST"])
def roboto():
    data=request.get_json()
    domanda=data.get("domanda","hi")
    giocatore=data.get("giocatore","broz")
    print(f">>> {giocatore}: {domanda}")
    esperto=choose_expert(domanda)
    print(f"[CAPITANO] Scelto: {esperto}")
    risposta=None
    if esperto=="DEEPSEEK": risposta=deepseek_cervello(domanda)
    elif esperto=="MISTRAL_ARTISTA": risposta=mistral_artista(domanda)
    else: risposta=gemini_capitano(domanda)
    if not risposta:
        print("Esperto fallito, entra OPENROUTER!")
        risposta=openrouter_panchina(domanda)
    if not risposta:
        risposta=f"Hiz {giocatore} xD lol. I'm here! Tell me more. I'm a little laggy asdasd :D."
    finale=force_habbo_english(risposta)
    finale=peace_check(finale)
    MEMORY[giocatore]=MEMORY.get(giocatore,[])[-9:]+[(domanda,finale)]
    print(f"[ROBOTO via {esperto}] {finale}")
    return jsonify({"roboto":finale,"esperto":esperto,"giocatore":giocatore,"squadra":check_squadra()})

@app.route("/", methods=["GET"])
def home():
    return "ROBOTO V10 ONLINE! Hiz broz xD lol. English Habbo only. Peace mode ON!"

if __name__=="__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT",10000)))
