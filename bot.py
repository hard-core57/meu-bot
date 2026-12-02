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
IMG_ENTRADA = "https://cdn.discordapp.com/attachments/1539682343596331060/1577686151928746115/Screenshot_20261129_173901_Discord.jpg?ex=6b11763a&is=6b1024ba&hm=9ca68d275b32dc9135c208600c4e904ee8431da7f65a0316d4299cc3dc02ed74&"
CANAL_ID = 1574583965073801266

def fazer_entrada(membro):
    t1 = "🛡️ **BEM-VINDO AO CYBER!** 🛡️\n\n"
    t2 = membro.mention + ", seja bem-vindo ao Cyber. "
    t3 = "Antes de tudo, tenha em mente que o senhor nao e especial. "
    t4 = "E bem provavel que ninguem aqui se importe com o senhor.\n\n"
    t5 = "Agora que o senhor ingressou, va primeiro ao canal "
    t6 = "<#1577326765263683654> e realize a sua verificacao.\n\n"
    t7 = "Caso
