# -*- coding: utf-8 -*-
import os
import discord
from discord.ext import commands
from discord.ui import View, Button
import google.generativeai as genai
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

genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel("gemini-2.0-flash")

IMG_SECRETARIA = "https://i.imgur.com/EXEMPLO.png"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True

bot = commands.Bot(command_prefix=["?", "!"], intents=intents)

async def responder_ia_ticket(texto, tipo):
    if tipo == "comprovar-compra":
        sistema = "Voce e a IA do CYBER, a Secretaria STA. Atenda ticket de COMPROVAR COMPRA. Peca as comprovacoes, confira e conclua. Responda em portugues, como uma pessoa."
    else:
        sistema = "Voce e a IA do CYBER, a Secretaria STA. Atenda ticket de DUVIDA. Explique o sistema de Comprovar. Responda em portugues, como uma pessoa."
    resp = model.generate_content(sistema + "\nUsuario: " + texto)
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
    overwrites = {
        guild.default_role: discord.PermissionOverwrite(view_channel=False),
        interaction.user: discord.PermissionOverwrite(view_channel=True, send_messages=True),
        guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True)
    }
    canal = await guild.create_text_channel(tipo + "-" + interaction.user.name, overwrites=overwrites)
    await interaction.response.send_message("Ticket criado: " + canal.mention, ephemeral=True)
    if tipo == "comprovar-compra":
        await canal.send(interaction.user.mention + " Manda suas comprovacoes que vou conferir.")
    else:
        await canal.send(interaction.user.mention + " Pode mandar sua duvida que eu explico.")

class PainelView(View):
    def __init__(self):
        super().__init__(timeout=None)
        b1 = Button(label="Comprovar Compra", style=discord.ButtonStyle.success, custom_id="comprovar")
        b1.callback = self.btn_comprovar
        self.add_item(b1)
        b2 = Button(label="Duvida", style=discord.ButtonStyle.danger, custom_id="duvida")
        b2.callback = self.btn_duvida
        self.add_item(b2)
    async def btn_comprovar(self, interaction):
        await abrir_ticket(interaction, "comprovar-compra")
    async def btn_duvida(self, interaction):
        await abrir_ticket(interaction, "duvida")

@bot.command(name="painel")
async def painel(ctx):
    embed = discord.Embed(title="Tickets de Comprovacoes", description="Comprou patente e deseja recebe-la? Abra um ticket de Comprovar Compra.\n\nFicou em duvida? Abra um ticket de duvida.\n\nAtendimento feito pela IA do CYBER.", color=0x00FF00)
    embed.set_footer(text="CYBER - Tickets de Comprovacoes")
    await ctx.send(embed=embed, view=PainelView())

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    await bot.process_commands(message)
    if message.content.startswith("?") or message.content.startswith("!"):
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
            resposta = "Deu erro na IA, tenta de novo: " + str(e)
    await message.channel.send(resposta)

@bot.event
async def on_ready():
    print("Bot online como " + str(bot.user))

bot.run(TOKEN)
