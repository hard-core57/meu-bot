import os
import asyncio
import discord
from discord.ext import commands
from flask import Flask
from threading import Thread
from openai import OpenAI

# --- Servidor pra não dormir no Render ---
app = Flask('')

@app.route('/')
def home():
    return "Bot online!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# --- Config ---
TOKEN = os.getenv("DISCORD_TOKEN")
OPENAI_KEY = os.getenv("OPENAI_API_KEY")

print(f"TOKEN ENCONTRADO: {'SIM' if TOKEN else 'NAO'}")
print(f"OPENAI ENCONTRADA: {'SIM' if OPENAI_KEY else 'NAO'}")

client_openai = OpenAI(api_key=OPENAI_KEY) if OPENAI_KEY else None

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.messages = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot online como {bot.user}")
    print(f"Servidores: {len(bot.guilds)}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    # Responde quando mencionam ou mandam DM
    if bot.user in message.mentions or isinstance(message.channel, discord.DMChannel):
        if not client_openai:
            await message.reply("IA sem chave configurada.")
            return

        pergunta = message.content.replace(f"<@{bot.user.id}>", "").strip()
        if not pergunta:
            pergunta = "Olá!"

        try:
            resp = client_openai.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "Você é o Cyber BOT, um assistente útil e direto no Discord."},
                    {"role": "user",
