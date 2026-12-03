import os
import threading
import requests
from flask import Flask
import discord
from discord.ext import commands
app = Flask(__name__)
@app.route('/')
def home():
 return "ok"
def site():
 p = int(os.environ.get("PORT", 10000))
 app.run(host="0.0.0.0", port=p)
th = threading.Thread(target=site)
th.daemon = True
th.start()
intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.presences = True
bot = commands.Bot(command_prefix=("!", "?"), intents=intents, help_command=None)
EID = 1577842436909170782
CANAL = 1574583965073801266
FOTO = "https://cdn.discordapp.com/attachments/1539682343596331060/1577984971899936808/Screenshot_20261201_131806_Claude.png?ex=6b128c86&is=6b113b06&hm=55ecb0165bf286d3ecb6509f116acac2e93e724572860e4c4f1f1474b653f7fd&"
N = chr(10)
ARROBA = chr(64)
EVERY = ARROBA + "everyone"
ORDEM = ["CR","2° CRD","DN","
