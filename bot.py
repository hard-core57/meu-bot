# -*- coding: utf-8 -*-
import os
import discord
from discord.ext import commands
from openai import OpenAI
from flask import Flask
import threading

# --- Flask para manter online no Render ---
app = Flask(__name__)

@app.route("/")
def home():
    return "CYBER online!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(target=run_flask, daemon=True).start()

# --- Configurações ---
TOKEN = os.environ.get("DISCORD_TOKEN")
client_ia = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot online como {bot.user}")
    await bot.change_presence(activity=discord.Game(name="CYBER | !painel"))

@bot.command(name="painel")
async def painel(ctx):
    embed = discord.Embed(
        title="CYBER - Painel",
        description="Bem-vindo ao painel do CYBER!\n\nEscolha uma opção abaixo:",
        color=0x00FF00
    )
    embed.add_field(name="1️⃣ Perfil", value="Veja seu perfil", inline=False)
    embed.add_field(name="2️⃣ Tickets", value="Abra um ticket de suporte", inline=False)
    embed.add_field(name="3️⃣ IA", value="Converse comigo, é só escrever no chat!", inline=False)
    embed.set_footer(text="CYBER • Suporte")
    await ctx.send(embed=embed)

@bot.command(name="perfil")
async def perfil(ctx):
    embed = discord.Embed(
        title=f"Perfil de {ctx.author.name}",
        description=f"Olá, {ctx.author.mention}! Esse é o seu perfil no CYBER.",
        color=0x00AAFF
    )
    embed.add_field(name="Usuário", value=str(ctx.author), inline=True)
    embed.add_field(name="ID", value=str(ctx.author.id), inline=True)
    embed.add_field(name="Entrou em", value=ctx.author.joined_at.strftime("%d/%m/%Y") if ctx.author.joined_at else "Não sei", inline=False)
    await ctx.send(embed=embed)

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    await bot.process_commands(message)

    # Se for comando, não responde como IA
    if message.content.startswith("!"):
        return

    # Se mencionar o bot ou mandar no DM, responde com IA
    if bot.user in message.mentions or isinstance(message.channel, discord.DMChannel) or True:
        # Só responde se for DM ou menção ou canal normal - responde em qualquer chat
        try:
           
