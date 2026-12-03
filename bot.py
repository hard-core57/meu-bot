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
bot = commands.Bot(command_prefix=("!", "?"), intents=intents, help_command=None)
EID = 1577842436909170782
CANAL = 1574583965073801266
N = chr(10)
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
 print("BOT ON:", bot.user)
@bot.event
async def on_message(msg):
 if msg.author.bot:
  return
 await bot.process_commands(msg)
@bot.event
async def on_member_join(member):
 c = bot.get_channel(CANAL)
 if not c:
  return
 t = "Comando de Defesa Cibernética"
 t += N
 t += N
 t += "👉 Entrada Cibernética 👉"
 t += N
 t += N
 t += "O membro "
 t += member.mention
 t += " ingressou oficialmente na Divisão."
 t += N
 t += N
 t += "Seja bem-vindo(a) ao sistema."
 t += N
 t += "Demonstre seu potencial e honre a Divisão."
 e = discord.Embed(title="Comando de Defesa Cibernética")
 e.description = t
 e.colour = 0x00FF00
 u = member.display_avatar.url
 e.set_thumbnail(url=u)
 e.set_footer(text="Cyber • Sistema de Entrada")
 await c.send(embed=e)
@bot.event
async def on_member_remove(member):
 c = bot.get_channel(CANAL)
 if not c:
  return
 a = "O membro "
 a += member.mention
 t = a + " saiu da Divisão."
 t += N
 t += N
 t += "Não aceitamos fracos."
 t += N
 t += "CYBER - SAÍDA"
 e = discord.Embed(title="CYBER - SAÍDA")
 e.description = t
 e.colour = 0xFF0000
 u = member.display_avatar.url
 e.set_thumbnail(url=u)
 e.set_footer(text="CYBER - SAÍDA")
 await c.send(embed=e)
@bot.command(name="cyber")
async def cyber(ctx):
 t = "CYBER - COMANDO DE DEFESA"
 t += N
 t += N
 t += "Fala, soldado! Estou online."
 e = discord.Embed(title="CYBER")
 e.description = t
 e.colour = 0xFFD700
 await ctx.send(embed=e)
@bot.command(name="cyber2")
async def cyber2(ctx):
 t = "CYBER 2 - CIBERNÉTICA"
 t += N
 t += N
 t += "Fala, soldado! CYBER 2 online."
 e = discord.Embed(title="CYBER 2 - CIBERNÉTICA")
 e.description = t
 e.colour = 0xFFD700
 await ctx.send(embed=e)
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
  stxt = N.join(subs)
 em = bot.get_emoji(EID)
 if em:
  et = str(em)
 else:
  et = ""
 titulo = member.display_name
 titulo += " " + et
 desc = "CYBER - COMANDO DE DEFESA"
 desc += N
 desc += "CYBER 2 - CIBERNÉTICA"
 desc += N
 desc += N
 desc += member.mention
 desc += N
 desc += st
 desc += N
 desc += cg
 e = discord.Embed(title=titulo)
 e.description = desc
 e.colour = 0xFFD700
 u = member.display_avatar.url
 e.set_thumbnail(url=u)
 info = "Cargo: " + cg
 info += N
 info += "Entrou: " + d
 info += N
 info += "Subs:"
 info += N
 info += stxt
 e.add_field("INFORMAÇÕES", info)
 p1 = "Obrigado por fazer"
 p2 = "parte da Divisão."
 p3 = "Sua dedicação faz"
 p4 = "a diferença em cada"
 p5 = "missão. Continue assim,"
 p6 = "honrando a Divisão."
 car = p1 + " " + p2
 car += N
 car += p3 + " " + p4
 car += N
 car += p5 + " " + p6
 car += N
 car += N
 car += "VOCÊ É ESSENCIAL"
 e.add_field("CARREIRA", car)
 e.set_footer(text="CYBER - PERFIL")
 await ctx.send(embed=e)
T = os.getenv("DISCORD_TOKEN")
bot.run(T)
