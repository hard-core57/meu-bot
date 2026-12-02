import os
import threading
from flask import Flask
import discord
from discord.ext import commands

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot online!"

def run_flask():
    app.run(host='0.0.0.0', port=10000)

threading.Thread(target=run_flask).start()

intents = discord.Intents.all()
bot = commands.Bot(
    command_prefix="?",
    intents=intents
)

FOTO = (
    "https://cdn.discordapp.com/"
    "attachments/1577306185390887036/"
    "1577358360200745051/"
    "Screenshot_20261201_131806_Claude.png?"
    "ex=6b1044f2&is=6b0ef372&"
    "hm=195a2a911c138eae8698d0"
    "96f7af30938a83a7e352be4b"
    "b9a8f2c961d6ff84e3&"
)

CANAL_ID = int(
    "1574" + "5839" + "6507" + "3801" + "266"
)
ID_VER = (
    "<#" + "1577" + "3267" + "6526" + "3683" + "654>"
)
ID_PAT = (
    "<#" + "1577" + "1300" + "5879" + "8080" + "030>"
)

def fazer_entrada(m):
    texto = (
        "**CYBER — MÁS VINDAS**\n\n"
        + m.mention
        + ", antes de tudo, tenha "
        + "em mente que o senhor "
        + "não é especial. É bem "
        + "provável que ninguém aqui "
        + "se importe com o senhor. "
        + "Aqui, seu desempenho e "
        + "suas atitudes falarão "
        + "por você.\n\n"
        + "**📋 PRIMEIROS PASSOS**\n\n"
        + "Vá primeiro ao canal "
        + ID_VER
        + " e realize sua "
        + "verificação.\n\n"
        + "Caso tenha comprado uma "
        + "patente, envie sua "
        + "solicitação com a devida "
        + "comprovação no canal "
        + ID_PAT
        + ". Após isso, poderá "
        + "retornar às atividades.\n\n"
        + "**Tudo está sendo "
        + "observado e avaliado.**"
    )
    e2 = discord.Embed(
        description=texto
    )
    e2.colour = 0x9400D3
    e2.set_author(
        name="Comando de Defesa Cibernética"
    )
    e2.set_footer(
        text="Developed by the administration"
    )
    return e2

@bot.event
async def on_ready():
    print("LOGADO")

@bot.event
async def on_member_join(member):
    canal = bot.get_channel(CANAL_ID)
    if canal:
        await canal.send(
            embed=fazer_entrada(member)
        )

@bot.command()
async def cyber(ctx, *, f=None):
    try:
        await ctx.message.delete()
    except:
        pass
    e = discord.Embed()
    e.description = f or "bom dia galera"
    e.colour = 0x9400D3
    e.set_image(url=FOTO)
    e.set_footer(
        text="Developed by the administration"
    )
    await ctx.send(embed=e)

@bot.command()
async def cyber2(ctx, *, f=None):
    try:
        await ctx.message.delete()
    except:
        pass
    e = discord.Embed()
    e.description = f or "bom dia galera"
    e.colour = 0x9400D3
    e.set_footer(
        text="Developed by the administration"
    )
    await ctx.send(embed=e)

@bot.command(name="entrada")
async def entrada(ctx, membro=None):
    try:
        await ctx.message.delete()
    except:
        pass
    if membro is None:
        await ctx.send(
            "Marca quem entrou. Ex: ?entrada @pessoa"
        )
        return
    canal = bot.get_channel(CANAL_ID)
    if canal:
        await canal.send(
            embed=fazer_entrada(membro)
        )
    else:
        await ctx.send(
            embed=fazer_entrada(membro)
        )

bot.run(os.getenv("DISCORD_TOKEN"))
