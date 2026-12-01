import discord
from discord.ext import commands
import os
import asyncio
import requests
from datetime import datetime, timezone, timedelta
from flask import Flask
import threading

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot online!"
def run_web():
    app.run(host='0.0.0.0', port=10000)
threading.Thread(target=run_web, daemon=True).start()

TOKEN = os.getenv("TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="?", intents=intents)

CARGO_ANALISTA_ID = 1539682206576943155
CATEGORIA_TICKET_ID = 123456789012345678
CARGOS_ALTOS_IDS = [1539682206576943155]

FOTO_CYBER = "https://cdn.discordapp.com/attachments/1577306185390887036/1577358360200745051/Screenshot_20261201_131806_Claude.png?ex=6b1044f2&is=6b0ef372&hm=195a2a911c138eae8698d096f7af30938a83a7e352be4bb9a8f2c961d6ff84e3&"
FOTO_PAINEL = "https://cdn.discordapp.com/attachments/1539682343596331060/1577414031789133975/Screenshot_20261201_165902_Google.jpg?ex=6b1078cc&is=6b0f272c&hm=306d9747713f8a52ac3c9997fa6d9f4489fb00e4e7f3ba4c1f4af255a93d32ab&"

def saudacao():
    agora = datetime.now(timezone(timedelta(hours=-3)))
    hora = agora.hour
    if 5 <= hora < 12:
        return "Bom dia"
    elif 12 <= hora < 18:
        return "Boa tarde"
    else:
        return "Boa noite"

def perguntar_ia(pergunta):
    r = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"},
        json={
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {"role": "system", "content": "Voce e um atendente educado de um servidor de Discord. Responda em portugues, de forma curta e clara
