# -*- coding: utf-8 -*-
import os
import discord
from discord.ext import commands
from discord.ui import View, Button
from openai import OpenAI
from flask import Flask
from threading import Thread

# --- Keep Alive pro Render ---
app = Flask(__name__)
@app.route('/')
def home():
    return "Bot online!"
def keep_alive():
    Thread(target=lambda: app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))).start()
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
        sistema = "Você é a IA do CYBER, a Secretária STA. Atenda ticket de COMPROVAR COMPRA. Peça as comprovações, confira o que mandarem, tire dúvidas e conclua o ticket. Responda em português com acentos, como uma pessoa."
    else:
        sistema = "Você é a IA do CYBER, a Secretária STA. Atenda ticket de DÚVIDA. Explique como funciona o sistema de Comprovar, patente, compra. Responda em português com acentos, como uma pessoa."
    resposta = client_ia.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": sistema}, {"role": "user", "content": texto}],
        max_tokens=600
    )
    return resposta.choices[0].message.content

@bot.command(name="cyber")
async def cyber(ctx, *, texto: str = None):
    if not texto:
        await ctx.send("Manda assim: `?cyber olá pessoal`")
        return
    try:
        await ctx.message.delete()
    except:
        pass
    embed = discord.Embed(description=texto, color=0x8B00FF)
    embed.set_image(url=IMG_SECRETARIA)
    embed.set_footer(text="Developed by the administration")
    await ctx.send(embed=embed)

@bot.command(name="cyber2")
async def cyber2(ctx, *, texto: str = None):
    if not texto:
        await ctx.send("Manda assim: `?cyber2
