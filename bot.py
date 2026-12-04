import os
import asyncio
import discord
from discord.ext import commands
from flask import Flask
from threading import Thread
from openai import OpenAI

app = Flask('')

@app.route('/')
def home():
    return "Bot online!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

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
    if bot.user in message.mentions or isinstance(message.channel, discord.DMChannel):
        if not client_openai:
            await message.reply("IA sem chave configurada.")
            return
        pergunta = message.content.replace(f"<@{bot.user.id}>", "").strip()
        if not pergunta:
            pergunta = "Ola!"
        try:
            resp = client_openai.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "system", "content": "Voce e o Cyber BOT, um assistente util e direto no Discord."}, {"role": "user", "content": pergunta}])
            await message.reply(resp.choices[0].message.content[:2000])
        except Exception as e:
            print(f"ERRO OPENAI: {e}")
            await message.reply("Deu erro na IA, tenta de novo.")
    await bot.process_commands(message)

async def main():
    if not TOKEN:
        print("ERRO: DISCORD_TOKEN nao encontrado!")
        return
    print("Tentando conectar o bot...")
    keep_alive()
    try:
        await bot.start(TOKEN)
    except Exception as e:
        print(f"BOT CAIU: {e}")

if __name__ == "__main__":
    asyncio.run(main())
