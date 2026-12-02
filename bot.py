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
CANAL_ID = 1574583965073801266

def fazer_entrada(m):
    a = "**CYBER — MÁS VINDAS**\n\n"
    b = m.mention + ", antes de tudo, "
    c = "tenha em mente que o senhor "
    d = "não é especial. É bem provável "
    e = "que ninguém aqui se importe "
    f = "com o senhor. Aqui, seu "
    g = "desempenho e suas atitudes "
    h = "falarão por você.\n\n"
    i = "**📋 PRIMEIROS PASSOS**\n\n"
    j = "Vá primeiro ao canal "
    k = "<#1577326765263683654> "
    l = "e realize sua verificação.\n\n"
    m2 = "Caso tenha comprado uma "
    n = "patente, envie sua solicitação "
    o = "com a devida comprovação "
    p = "no canal "
    q = "<#1577130058798080030>. "
    r = "Após isso, poderá retornar "
    s = "às atividades.\n\n"
    t = "**Tudo está sendo observado "
    u = "e avaliado.**"
    texto = a+b+c+d+e+f+g+h+i+j+k+l+m2+n+o+p+q+r+s+t+u
    e2 = discord.Embed(description=texto)
    e2.colour = 0x9400D3
    e2.set_author(name="Comando de Defesa Cibernética")
    e2.set_footer(text="Developed by the administration")
    return e2

@bot.event
async def on_ready():
    print("LOGADO")

@bot.event
async def on_member_join(member):
    canal =
