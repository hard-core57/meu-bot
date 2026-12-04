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

client_ia = genai.Client(api_key=GEMINI_KEY)
IMG_SECRETARIA = "https://i.imgur.com/EXEMPLO.png"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True

bot = commands.Bot(command_prefix=["?", "!"], intents=intents)

async def responder_ia_ticket(texto, tipo):
    if tipo == "comprovar-compra":
        sistema = "Voce e a IA do CYBER, a Secretaria STA. Atenda ticket de COMPROVAR COMPRA. Responda curto e direto em portugues."
    else:
        sistema = "Voce e a IA do CYBER, a Secretaria STA. Atenda ticket de DUVIDA. Responda curto e direto em portugues."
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
    status = str(membro.status)
    status = status.replace("dnd", "Nao Perturbe")
    status = status.replace("online", "Online")
    status = status.replace("idle", "Ausente")
    status = status.replace("offline", "Offline")
    cargo = membro.top_role.name
    if cargo == "@everyone":
        cargo = "Sem cargo"
    embed = discord.Embed(color=0xFFD700)
    embed.set_author(name=membro.display_name)
    embed.set_thumbnail(url=membro.display_avatar.url)
    embed.description = "@" + membro.display_name + "\n" + status + "\n" + cargo + "\n\n**INFO**\nCargo: " + cargo + "\nEntrou: " + str(membro.joined_at)
    embed.set_footer(text="CYBER - PERFIL")
    await ctx.send(embed=embed)

async def abrir_ticket(interaction, tipo):
    guild = interaction.guild
    overwrites = dict()
    p1 = discord.PermissionOverwrite(view_channel=False)
    overwrites[guild.default_role] = p1
    p2 = discord.PermissionOverwrite(view_channel=True, send_messages=True)
    overwrites[interaction.user] = p2
    overwrites[guild.me] = p2
    nome_canal = tipo + "-" + interaction.user.name
    canal = await guild.create_text_channel(nome_canal, overwrites=overwrites)
    await interaction.response.send_message("Ticket criado: " + canal.mention, ephemeral=True)
    if tipo == "comprovar-compra":
        msg = interaction.user.mention + " Manda suas comprovacoes que vou conferir."
        await canal.send(msg)
    else:
        msg = interaction.user.mention + " Pode mandar sua duvida que eu explico."
        await canal.send(msg)

async def btn_comprovar_click(interaction):
    await abrir_ticket(interaction, "comprovar-compra")

async def btn_duvida_click(interaction):
    await abrir_ticket(interaction, "duvida")

@bot.command(name="painel")
async def painel(ctx):
    embed = discord.Embed(title="Tickets de Comprovacoes", description="Comprou patente e deseja recebe-la? Abra um ticket de Comprovar Compra.\n\nFicou em duvida? Abra um ticket de duvida.\n\nAtendimento feito pela IA do CYBER.", color=0x00FF00)
    embed.set_footer(text="CYBER - Tickets de Comprovacoes")
    view = View(timeout=None)
    b1 = Button(label="Comprovar Compra", style=discord.ButtonStyle.success, custom_id="comprovar")
    b1.callback = btn_comprovar_click
    view.add_item(b1)
    b2 = Button(label="Duvida", style=discord.ButtonStyle.danger, custom_id="duvida")
    b2.callback = btn_duvida_click
    view.add_item(b2)
    await ctx.send(embed=embed, view=view)

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    await bot.process_commands(message)
    if message.content.startswith("?"):
        return
    if message.content.startswith("!"):
        return
    nome = message.channel.name
    if nome.startswith("comprovar-compra-"):
        tipo = "comprovar-compra"
    elif nome.startswith("duvida-"):
        tipo = "duvida"
    else:
        return
    async with message.channel.typing():
        try:
            resposta = await responder_ia_ticket(message.content, tipo)
        except Exception as e:
            print("ERRO IA:", e)
            resposta = "Deu erro na IA, tenta de novo: " + str(e)
    await message.channel.send(resposta)

@bot.event
async def on_ready():
    print("Bot online como " + str(bot.user))

bot.run(TOKEN)
