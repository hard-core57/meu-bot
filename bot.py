# -*- coding: utf-8 -*-
import os
import asyncio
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
    Thread(target=lambda: app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))).start()
keep_alive()

TOKEN = os.environ.get("DISCORD_TOKEN")
print("TOKEN ENCONTRADO:", "SIM" if TOKEN else "NAO - FALTA NO RENDER")
client_ia = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

IMG_SECRETARIA = "https://i.imgur.com/EXEMPLO.png"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True

bot = commands.Bot(command_prefix=["?", "!"], intents=intents)

async def responder_ia_ticket(texto, tipo):
    try:
        if tipo == "comprovar-compra":
            sistema = "Voce e a IA do CYBER, a Secretaria STA. Atenda ticket de COMPROVAR COMPRA. Peca as comprovacoes, confira e conclua. Responda em portugues, como uma pessoa."
        else:
            sistema = "Voce e a IA do CYBER, a Secretaria STA. Atenda ticket de DUVIDA. Explique o sistema de Comprovar. Responda em portugues, como uma pessoa."
        resp = client_ia.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "system", "content": sistema}, {"role": "user", "content": texto}],
            max_tokens=600
        )
        return resp.choices[0].message.content
    except Exception as e:
        print("ERRO NA IA:", e)
        return "Opa, deu um erro aqui na minha IA, mas ja vi tua mensagem. Manda de novo que eu tento responder, ou espera um adm."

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

class PainelView(View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Comprovar Compra", style=discord.ButtonStyle.success, custom_id="comprovar")
    async def comprovar(self, interaction, button):
        await abrir_ticket(interaction, "comprovar-compra")
