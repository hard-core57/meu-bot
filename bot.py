# -*- coding: utf-8 -*-
import os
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

int
