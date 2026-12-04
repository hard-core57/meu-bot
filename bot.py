# -*- coding: utf-8 -*-
import os
import asyncio
import discord
from discord.ext import commands
from discord.ui import View, Button
from google import genai
from flask import Flask
from threading import Thread

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot online!"

def keep_alive():
    Thread(target=lambda: app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))).start()
keep_alive()

TOKEN = os.environ.get("DISCORD_TOKEN")
GEMINI_KEY = os.environ.get("GEMINI_API_KEY")
print("TOKEN ENCONTRADO:", "SIM" if TOKEN else "NAO")
print("GEMINI ENCONTRADO:", "SIM" if GEMINI_KEY else "NAO")

client_ia = genai.Client(api_key=GEMINI_KEY)

IMG_SECRETARIA = "https://i.imgur.com/EXEMPLO.png"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True

bot = commands.Bot(command_prefix=["?", "!"], intents=intents)

async def responder_ia_ticket(texto, tipo):
    if tipo == "comprovar-compra":
        sistema = "Voce e a IA do CYBER, a Secretaria STA. Atenda ticket de COMPROVAR COMPRA. Peca as comprovacoes, confira e conclua. Responda em portugues, como uma pessoa. Responda curto e direto."
    else:
        sistema = "Voce e a IA do CYBER, a Secretaria STA. Atenda ticket de DUVIDA. Explique o sistema de Comprovar. Responda em portugues, como uma pessoa. Responda curto e direto."
    resp = await asyncio.to_thread(client_ia.models.generate_content, model="gemini-2.5-flash-lite", contents=sistema + "\nUsuario: " + texto)
    return resp.text

@bot.command(name="cyber")
async def cyber(ctx, *, texto=None):
    if not texto:
        await ctx.send("Manda assim: ?cyber ola pessoal")
        return
    try:
        await ctx.message.delete()
    except Exception:
        pass
    embed = discord.Embed(description=texto, color=0x8B00FF)
    embed.set_image(url=IMG_SECRETARIA)
    embed.set_footer(text="Developed by the administration")
    await ctx.send(embed=embed)

@bot.command(name="cyber2")
async def cyber2(ctx, *, texto=None):
    if not texto:
        await ctx.send("Manda assim: ?cyber2 vamos comer?")
        return
    try:
        await ctx.message.delete()
    except Exception:
        pass
    embed = discord.Embed(description=texto, color=0x8B00FF)
    embed.set_footer(text="Developed by the administration")
    await ctx.send(embed=embed)

@bot.command(name="perfil")
async def perfil(ctx, membro=None):
    if membro is None:
        membro = ctx.author
    status = str(membro.status).replace("dnd", "Nao Perturbe").replace("online", "Online").replace("idle", "Ausente").replace("offline", "Offline")
    cargo = membro.top_role.name
    if cargo == "@everyone":
        cargo = "Sem cargo"
    embed = discord.Embed(color=0xFFD700)
    embed.set_author(name=membro.display_name)
    embed.set_thumbnail(url=membro.display_avatar.url)
    embed.description = "@" + membro.display_name + "\n" + status + "\n" + cargo + "\n\n**INFO**\nCargo: " + cargo + "\nEntrou: " + str(membro.joined_at) + "\n\nSubs:\n  [AFEx] Afiliados\n------Afiliacao------\n  [TAF] Aplicador\n  [TAF-SUP] Supervisor\n  [EQAT-D] Diretor\n  [CFN] Cibernetico em Teste\n  [CD] Corpo Diretivo\n------Subcargos------\n  [SlsOp] Sistema Operacional\n\n**CARREIRA**\nObrigado por fazer parte da Divisao.\nContinue honrando a Divisao.\n\n**VOCE E ESSENCIAL**"
    embed.set_footer(text="CYBER - PERFIL")
    await ctx.send(embed=embed)

async def abrir_ticket(interaction, tipo):
    guild = interaction.guild
    overwrites = dict()
    overwrites[guild.default_role] = discord.PermissionOverwrite(view_channel=False)
    overwrites[interaction.user] = discord.PermissionOverwrite(view_channel=True, send_messages=True)
    overwrites[guild.me] = discord.PermissionOverwrite(view_channel=True, send_messages=True)
    canal = await guild.create_text_channel(tipo + "-" + interaction.user.name, overwrites=overwrites)
    await interaction.response.send_message("Ticket criado: " + canal.mention, ephemeral=True)
    if tipo == "comprovar-compra":
        await canal.send(interaction.user.mention + " Manda suas comprovacoes que vou conferir.")
    else:
        await canal.send(interaction.user.mention + " Pode mandar sua duvida que eu explico.")

class PainelView(View):
    def __init__(self
