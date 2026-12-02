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
bot = commands.Bot(command_prefix="?", intents=intents)

FOTO_CYBER = "https://cdn.discordapp.com/attachments/1577306185390887036/1577358360200745051/Screenshot_20261201_131806_Claude.png?ex=6b1044f2&is=6b0ef372&hm=195a2a911c138eae8698d096f7af30938a83a7e352be4bb9a8f2c961d6ff84e3&"
IMAGEM_ENTRADA = "https://cdn.discordapp.com/attachments/1539682343596331060/1577686151928746115/Screenshot_20261129_173901_Discord.jpg?ex=6b11763a&is=6b1024ba&hm=9ca68d275b32dc9135c208600c4e904ee8431da7f65a0316d4299cc3dc02ed74&"

@bot.event
async def on_ready():
    print(f"LOGADO COMO {bot.user}")

@bot.command()
async def cyber(ctx, *, f=None):
    try:
        await ctx.message.delete()
    except:
        pass
    e = discord.Embed()
    e.description = f or "bom dia galera"
    e.colour = 0x9400D3
    e.set_image(url=FOTO_CYBER)
    e.set_footer(text="Developed by the administration")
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
    e.set_footer(text="Developed by the administration")
    await ctx.send(embed=e)

@bot.command(name="entrada")
async def entrada(ctx, membro: discord.Member = None):
    try:
        await ctx.message.delete()
    except:
        pass

    alvo = membro or ctx.author

    texto = f"""⚡ **CYBER - MÁS VINDAS** ⚡
🛡️ **BEM-VINDO À CYBER!** 🛡️

{alvo.mention}, bem-vindo à Cyber. Antes de tudo, tenha em mente que você não é especial. E também é bem provável que ninguém aqui se importe com você.

Agora que você chegou aqui, primeiro vá ao canal <#1577326765263683654> e se verifique.

Depois disso, caso tenha comprado sua patente, peço que envie a solicitação e a comprovação da compra em <#1577130058798080030>. Logo após, volte às suas atividades.

Lembre-se de que tudo está sendo observado e avaliado. Tenha um bom dia."""

    e = discord.Embed(description=texto, colour=0x9400D3)
    e.set_image(url=IMAGEM_ENTRADA)
    e.set_footer(text="Developed by the administration")
    await ctx.send(embed=e)

bot.run(os.getenv("DISCORD_TOKEN"))
