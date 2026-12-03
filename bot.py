# -*- coding: utf-8 -*-
import os
import discord
from discord.ext import commands
from openai import OpenAI
from flask import Flask
import threading

app = Flask(__name__)

@app.route("/")
def home():
    return "CYBER online!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(target=run_flask, daemon=True).start()

TOKEN = os.environ.get("DISCORD_TOKEN")
client_ia = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot online como {bot.user}")

@bot.command(name="painel")
async def painel(ctx):
    embed = discord.Embed(title="CYBER - Painel", description="Bem-vindo ao painel do CYBER!", color=0x00FF00)
    embed.add_field(name="Perfil", value="Use !perfil para ver seu perfil", inline=False)
    embed.add_field(name="IA", value="E so escrever no chat que eu respondo!", inline=False)
    embed.set_footer(text="CYBER - Suporte")
    await ctx.send(embed=embed)

@bot.command(name="perfil")
async def perfil(ctx):
    embed = discord.Embed(title=f"Perfil de {ctx.author.name}", description=f"Ola, {ctx.author.mention}! Esse e o seu perfil.", color=0x00AAFF)
    embed.add_field(name="Usuario", value=str(ctx.author), inline=True)
    await ctx.send(embed=embed)

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    await bot.process_commands(message)
    if message.content.startswith("!"):
        return
    texto = message.content.strip()
    if not texto:
        return
    resposta = client_ia.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Voce e a IA do CYBER, assistente simpatica. Responda em portugues brasileiro com acentos corretos."},
            {"role": "user", "content": texto}
        ]
    )
    await message.channel.send(resposta.choices[0].message.content[:2000])

bot.run(TOKEN)
