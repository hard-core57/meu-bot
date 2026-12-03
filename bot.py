# -*- coding: utf-8 -*-
import os
import discord
from discord.ext import commands
from discord.ui import View, Button
from openai import OpenAI
from flask import Flask
from threading import Thread

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot online!"

def keep_alive():
    Thread(
        target=lambda: app.run(
            host="0.0.0.0",
            port=int(os.environ.get("PORT", 10000))
        )
    ).start()

keep_alive()

TOKEN = os.environ.get("DISCORD_TOKEN")
client_ia = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

IMG_SECRETARIA = "https://i.imgur.com/EXEMPLO.png"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True

bot = commands.Bot(command_prefix=["?", "!"], intents=intents)

async def responder_ia_ticket(texto, tipo):
    if tipo == "comprovar-compra":
        sistema = "Voce e a IA do CYBER, a Secretaria STA. Atenda ticket de COMPROVAR COMPRA. Peca as comprovacoes, confira o que mandarem e conclua o ticket. Responda em portugues, como uma pessoa."
    else:
        sistema = "Voce e a IA do CYBER, a Secretaria STA. Atenda ticket de DUVIDA. Explique como funciona o sistema de Comprovar, patente e compra. Responda em portugues, como uma pessoa."
    resp = client_ia.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": sistema},
            {"role": "user", "content": texto}
        ],
        max_tokens=600
    )
   
