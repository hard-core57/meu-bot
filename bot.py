import os
import discord
from discord.ext import commands
from flask import Flask
from threading import Thread

# --- KEEP ALIVE P/ RENDER ---
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot online!"

def run_flask():
    app.run(host="0.0.0.0", port=10000)

def keep_alive():
    Thread(target=run_flask, daemon=True).start()

# --- BOT ---
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="?", intents=intents, help_command=None)

@bot.event
async def on_ready():
    print(f"Bot online como {bot.user}")

# --- REGISTRO ---
# Salva quem já se registrou
registrados = set()

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    # Se for DM ou canal de registro, deixa passar pro comando também
    # IMPORTANTE: essa linha no final é o que faz ?painel funcionar
    await bot.process_commands(message)

@bot.command(name="painel")
async def painel(ctx):
    embed = discord.Embed(
        title="📋 PAINEL CYBER",
        description="Use os comandos abaixo:",
        color=0x00FF00
    )
    embed.add_field(name="?registrar", value="Se registrar no sistema", inline=False)
    embed.add_field(name="?perfil", value="Ver seu perfil", inline=False)
    embed.add_field(name="?cyber", value="Falar com a IA", inline=False)
    await ctx.send(embed=embed)

@bot.command(name="registrar")
async def registrar(ctx):
    if ctx.author.id in registrados:
        await ctx.send(f"{ctx.author.mention} tu já tá registrado!")
        return

    registrados.add(ctx.author.id)
    await ctx.send(f"✅ {ctx.author.mention} registrado com sucesso! Agora usa `?painel`")

@bot.command(name="perfil")
async def perfil(ctx):
    status = "✅ Registrado" if ctx.author.id in registrados else "❌ Não registrado"
    await ctx.send(f"👤 {ctx.author.mention}\nStatus: {status}")

@bot.command(name="cyber")
async def cyber(ctx, *, texto=None):
    if not texto:
        await ctx.send("Fala aí, usa assim: `?cyber oi tudo bem?`")
        return
    await ctx.send(f"🤖 Cyber: Recebi sua mensagem: `{texto}`")

# --- INICIA ---
keep_alive()
TOKEN = os.getenv("DISCORD_TOKEN")
print("TOKEN ENCONTRADO" if TOKEN else "TOKEN NÃO ENCONTRADO")
bot.run(TOKEN)
