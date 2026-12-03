import os, threading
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
threading.Thread(target=site, daemon=True).start()
intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.presences = True
bot = commands.Bot(command_prefix=["!", "?"], intents=intents)
EID = 1577842436909170782
CANAL = 1574583965073801266
SIGLAS = ["CR","CRD","DN","CMT","SCMT","AE","STA","CO","CI","EC","OR","TM","AP","CNDT"]
def cargo_p(member):
 nomes = [r.name for r in member.roles]
 for s in SIGLAS:
  for n in nomes:
   if s in n:
    return n
 return "Sem cargo"
def cor_cargo(member):
 p = cargo_p(member)
 for r in member.roles:
  if r.name == p:
   if r.color.value != 0:
    return r.color
   return 0x2B2D31
 return 0x2B2D31
@bot.event
async def on_ready():
 print("on")
@bot.event
async def on_member_join(member):
 c = bot.get_channel(CANAL)
 if not c:
  return
 a = "O membro " + member.mention
 t = a + " entrou na Divisao."
 t += "\n\nSeja bem-vindo, soldado!"
 t += "\nMostre seu potencial!"
 e = discord.Embed(title="ENTRADA CIBERNETICA", description=t, color=0x00FF00)
 e.set_thumbnail(url=member.display_avatar.url)
 e.set_footer(text="CYBER - ENTRADA")
 await c.send(embed=e)
@bot.event
async def on_member_remove(member):
 c = bot.get_channel(CANAL)
 if not c:
  return
 a = "O membro " + member.mention
 t = a + " saiu da Divisao."
 t += "\n\nNao aceitamos fracos."
 e = discord.
