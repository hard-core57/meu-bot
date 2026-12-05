import discord
from discord.ext import commands
import json
import os
import re
from flask import Flask
from threading import Thread

# PARTE QUE O RENDER PEDE
app = Flask('')
@app.route('/')
def home():
    return "Bot online!"
def run_web():
    port = int(os.environ.get("PORT", 10000))
    print(f"Ligando site na porta {port}")
    app.run(host="0.0.0.0", port=port)
Thread(target=run_web, daemon=True).start()
print("Site ligado, agora vou ligar o bot...")

intents = discord.Intents.all()
bot = commands.Bot(command_prefix=["!", ";", "?"], intents=intents)

ARQUIVO = "perfis.json"
if not os.path.exists(ARQUIVO):
    with open(ARQUIVO, "w") as f:
        json.dump({}, f)

def carregar():
    with open(ARQUIVO) as f:
        return json.load(f)

def salvar(dados):
    with open(ARQUIVO, "w") as f:
        json.dump(dados, f, indent=4)

def pegar_dados(user_id):
    dados = carregar()
    uid = str(user_id)
    if uid not in dados:
        dados[uid] = {"patrulhamentos": 0, "treinos": 0, "tafs": 0, "medalhas": 0, "decoracao": "Sem decoração ainda."}
        salvar(dados)
    if "tafs" not in dados[uid]:
        dados[uid]["tafs"] = 0
    if "medalhas" not in dados[uid]:
        dados[uid]["medalhas"] = 0
        salvar(dados)
    return dados[uid]

MAPA_CARGOS = {
    "CR": "CR",
    "CRD": "2° CRD",
    "DN": "DN",
    "CMT": "CMT",
    "SC
