# -*- coding: utf-8 -*-
import os
import discord
from discord.ext import commands
from discord.ui import View, Button
from openai import OpenAI

TOKEN = os.environ.get("DISCORD_TOKEN")
client_ia = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

IMG_SECRETARIA = "COLOQUE_AQUI_O_LINK_DA_IMAGEM"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True

bot = commands.Bot(command_prefix=["?", "!"], intents=intents)

async def responder_ia_ticket(texto, tipo):
    if tipo == "comprovar-compra":
        sistema = "Você é a IA do CYBER, a Secretária STA. Você está atendendo um ticket de COMPROVAR COMPRA. Peça as comprovações certinho, confira o que a pessoa mandar, tire dúvidas sobre a compra e conclua o ticket. Responda sempre em português com acentos, como uma pessoa, não com mensagem pronta."
    else:
        sistema = "Você é a IA do CYBER, a Secretária STA. Você está atendendo um ticket de DÚVIDA. Explique como funciona o sistema de Comprovar, patente, compra, tudo que a pessoa perguntar. Responda sempre em português com acentos, como uma pessoa, não com mensagem pronta."

    resposta = client_ia.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": sistema},
            {"role": "user", "content": texto}
        ],
        max_tokens=600
    )
    return resposta.choices[0].message.content

# ---------------- ?cyber ----------------
# Ex: ?cyber olá pessoal -> bot manda embed roxo COM foto com o texto "olá pessoal"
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
    embed.set
