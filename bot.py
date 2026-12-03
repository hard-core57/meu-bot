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
th = threading.Thread(target=site)
th.daemon = True
th.start()
intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.presences = True
bot = commands.Bot("!", intents=intents)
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
 t = a + " entrou na Divisão."
 t += "\n\nSeja bem-vindo, soldado!"
 t += "\nMostre seu potencial!"
 t += "\nCYBER - ENTRADA"
 e = discord.Embed(title="CYBER - ENTRADA")
 e.description = t
 e.colour = 0x00FF00
 u = member.display_avatar.url
 e.set_thumbnail(url=u)
 e.set_footer(text="CYBER - ENTRADA")
 await c.send(embed=e)
@bot.event
async def on_member_remove(member):
 c = bot.get_channel(CANAL)
 if not c:
  return
 a = "O membro "
 a += member.mention
 t = a + " saiu da Divisão."
 t += "\n\nNão aceitamos fracos."
 t += "\nCYBER - SAÍDA"
 e = discord.Embed(title="CYBER - SAÍDA")
 e.description = t
 e.colour = 0xFF0000
 u = member.display_avatar.url
 e.set_thumbnail(url=u)
 e.set_footer(text="CYBER - SAÍDA")
 await c.send(embed=e)
@bot.command(name="perfil")
async def perfil(ctx, member=None):
 if member is None:
  member = ctx.author
 d = member.joined_at.strftime('%d/%m/%Y %H:%M:%S')
 if member.status == discord.Status.online:
  st = "Online"
 elif member.status == discord.Status.idle:
  st = "Ausente"
 elif member.status == discord.Status.dnd:
  st = "Não Perturbe"
 else:
  st = "Offline"
 cg = cargo_p(member)
 subs = []
 for r in member.roles:
  if r.name == "@everyone":
   continue
  if r.name == cg:
   continue
  subs.append(r.name)
 if len(subs) == 0:
  stxt = "Nenhum"
 else:
  stxt = "\n".join(subs)
 em = bot.get_emoji(EID)
 if em:
  et = str(em)
 else:
  et = ""
 titulo = member.display_name
 titulo += " " + et
 desc = "CYBER - COMANDO DE DEFESA"
 desc += "\nCYBER 2 - CIBERNÉTICA"
 desc += "\n\n" + member.mention
 desc += "\n" + st
 desc += "\n" + cg
 e = discord.Embed(title=titulo)
 e.description = desc
 e.colour = 0xFFD700
 u = member.display_avatar.url
 e.set_thumbnail(url=u)
 info = "Cargo: " + cg
 info += "\nEntrou: " + d
 info += "\nSubs:\n" + stxt
 e.add_field("INFORMAÇÕES", info, False)
 p1 = "Obrigado por fazer"
 p2 = "parte da Divisão."
 p3 = "Sua dedicação faz"
 p4 = "a diferença em cada"
 p5 = "missão. Continue assim,"
 p6 = "honrando a Divisão."
 car = p1 + " " + p2
 car += "\n" + p3 + " " + p4
 car += "\n" + p5 + " " + p6
 car += "\n\nVOCÊ É ESSENCIAL"
 e.add_field("CARREIRA", car, False)
 e.set_footer(text="CYBER - PERFIL")
 await ctx.send(embed=e)
T = os.getenv("DISCORD_TOKEN")
bot.run(T)
