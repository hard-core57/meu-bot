import os
import threading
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
threading.Thread(
 target=site,
 daemon=True
).start()
intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.presences = True
bot = commands.Bot(
 command_prefix=["!", "?"],
 intents=intents
)
EID = 1577842436909170782
CANAL = 1574583965073801266
SIGLAS = ["CR","CRD","DN"]
SIGLAS += ["CMT","SCMT","AE"]
SIGLAS += ["STA","CO","CI"]
SIGLAS += ["EC","OR","TM"]
SIGLAS += ["AP","CNDT"]
def cargo_p(member):
 nomes = [r.name for r in member.roles]
 for s in SIGLAS:
  for n in nomes:
   if s in n:
    return n
 return "Sem cargo"
@bot.event
async def on_ready():
 print("on")
@bot.event
async def on_member_join(member):
 c = bot.get_channel(CANAL)
 if not c:
  return
 a = "O membro "
 a += member.mention
 t = a + " entrou."
 t += "\n\nBem-vindo!"
 e = discord.Embed(
  title="ENTRADA",
  description=t,
  color=0x00
