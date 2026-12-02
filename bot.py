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

# TROCA PELO ID DO CANAL DE BOAS-VINDAS
CANAL_BOAS_VINDAS_ID = 123456789012345678

def criar_embed_entrada(membro):
    texto = f"""⚡ **CYBER - MÁS VINDAS** ⚡
🛡️ **BEM-VINDO À CYBER!** 🛡️

{membro.mention}, seja bem-vindo à Cyber. Antes de qualquer coisa, tenha em mente que o senhor não é especial. Ademais, é bem provável que ninguém aqui se importe com o senhor.

Agora que o senhor ingressou, dirija-se primeiramente ao canal <#1577326765263683654> e realize a sua verificação.

Posteriormente, caso o senhor tenha adquirido sua patente, solicitamos que envie a requisição juntamente com a comprovação da compra no canal <#1577130058798080030>. Após isso, retorne às suas atividades.

Ressaltamos que todas as suas ações estão sendo observadas e avaliadas. Desejamos ao senhor um bom dia."""

    e = discord.Embed(description=texto, colour
