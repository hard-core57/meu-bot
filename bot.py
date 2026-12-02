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

FOTO = "https://cdn.discordapp.com/attachments/1577306185390887036/1577358360200745051/Screenshot_20261201_131806_Claude.png?ex=6b1044f2&is=6b0ef372&hm=195a2a911c138eae8698d096f7af30938a83a7e352be4bb9a8f2c961d6ff84e3&"
IMG = "https://cdn.discordapp.com/attachments/1539682343596331060/1577686151928746115/Screenshot_20261129_173901_Discord.jpg?ex=6b11763a&is=6b1024ba&hm=9ca68d275b32dc9135c208600c4e904ee8431da7f65a0316d4299cc3dc02ed74&"
CANAL_ID = 1574583965073801266

def fazer_entrada(m):
    a = "🛡️ **BEM-VINDO AO CYBER!** 🛡️\n\n"
    b = m.mention + ", seja bem-vindo "
    c = "ao Cyber. Antes de tudo, "
    d = "tenha em mente que o senhor "
    e = "nao e especial. E bem provavel "
    f = "que ninguem aqui se importe "
    g = "com o senhor.\n\n"
    h = "Va primeiro ao canal "
    i = "<#1577326765263683654> "
    j = "e realize a sua verificacao.\n\n"
    k = "Caso tenha comprado patente, "
    l = "envie a solicitacao com a "
    m2 = "comprovacao em "
    n = "<#1577130058798080030>. "
    o = "Depois volte as atividades.\n\n"
    p = "Tudo esta sendo observado "
    q = "e avaliado. Tenha um bom dia."
    texto = a+b+c+d+e+f+g+h+i+j+k+l+m2+n+o+p+q
    e2 = discord.Embed(description=texto)
    e2.colour = 0x9400D3
    e2.set_author(name="CYBER - BOAS VINDAS")
    e2.set_image(url=IMG)
    e2.set_footer(text="Developed by the administration")
    return e2

@bot.event
async def on_ready():
    print("LOGADO")

@bot.event
async def on_member_join(member):
    canal = bot.get_channel(CANAL_ID)
    if canal:
        await canal.send(embed=fazer_entrada(member))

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
    if membro is None:
        await ctx.send("Marca quem entrou. Ex: ?entrada @pessoa")
        return
    await ctx.send(embed=fazer_entrada(membro))

bot.run(os.getenv("DISCORD_TOKEN"))
