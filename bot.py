import os
import threading
from flask import Flask
import discord
from discord.ext import commands

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot online!"

def rodar_site():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(
    target=rodar_site,
    daemon=True
).start()

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.presences = True

bot = commands.Bot(
    command_prefix=["!", "?"],
    intents=intents
)

EMOJI_ID = 1577842436909170782

CARGOS = [
    "CR",
    "2° CRD",
    "DN",
    "CMT",
    "SCMT",
    "Alto Escalão",
    "STA",
    "Chefe de Operações",
    "Coordenador de Intelig",
    "Analista Estratégico",
    "Especialista em Cript
