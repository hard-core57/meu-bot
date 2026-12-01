from flask import Flask
import threading
app = Flask(__name__)
@app.route('/')
def home():
    return "Bot online!"
def run_web():
    app.run(host='0.0.0.0', port=10000)
threading.Thread(target=run_web).start()
import discord
from discord.ext import commands
import os

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="?", intents=intents)

FOTO_1 = "https://cdn.discordapp.com/attachments/1577306185390887036/1577358360200745051/Screenshot_20261201_131806_Claude.png?ex=6b1044f2&is=6b0ef372&hm=195a2a911c138eae8698d096f7af30938a83a7e352be4bb9a8f2c961d6ff84e3&"

@bot.event
async def on_ready():
    print(f"LOGADO COMO {bot.user}")

@bot.command()
async def cyber(ctx, *, f=None):
    try: await ctx.message.delete()
    except: pass
    e = discord.Embed()
    e.title = "Developed by the administration"
    e.description = f or "bom dia galera"
    e.colour = 0x9400D3
    e.set_image(url=FOTO_1)
    e.set_footer(text="Developed by the administration")
    await ctx.send(embed=e)

@bot.command()
async def cyber2(ctx, *, f=None):
    try: await ctx.message.delete()
    except: pass
    e = discord.Embed()
    e.title = "Developed by the administration"
    e.description = f or "bom dia galera"
    e.colour = 0x9400D3
    e.set_footer(text="Developed by the administration")
    await ctx.send(embed=e)

bot.run(TOKEN)
