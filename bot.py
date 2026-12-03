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
FOTO_CYBER = 1577984971984076823
CANAL = 1574583965073801266
N = chr(10)
ARROBA = chr(64)
EVERY = ARROBA + "everyone"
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
async def on_command_error(ctx, error):
 print("ERRO COMANDO:", error)
 try:
  await ctx.send("Erro no comando: " + str(error))
 except:
  pass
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
 t = "Comando de Defesa Cibernetica"
 t += N
 t += N
 t += "Entrada Cibernetica"
 t += N
 t += N
 t += "O membro "
 t += member.mention
 t += " ingressou oficialmente na Divisao."
 t += N
 t += N
 t += "Seja bem-vindo(a) ao sistema."
 t += N
 t += "Demonstre seu potencial e honre a Divisao."
 e = discord.Embed(title="Comando de Defesa Cibernetica")
 e.description = t
 e.colour = 0x00FF00
 u = member.display_avatar.url
 e.set_thumbnail(url=u)
 e.set_footer(text="Cyber - Sistema de Entrada")
 await c.send(embed=e)
@bot.event
async def on_member_remove(member):
 c = bot.get_channel(CANAL)
 if not c:
  return
 a = "O membro "
 a += member.mention
 t = a + " saiu da Divisao."
 t += N
 t += N
 t += "Nao aceitamos fracos."
 t += N
 t += "CYBER - SAIDA"
 e = discord.Embed(title="CYBER - SAIDA")
 e.description = t
 e.colour = 0xFF0000
 u = member.display_avatar.url
 e.set_thumbnail(url=u)
 e.set_footer(text="CYBER - SAIDA")
 await c.send(embed=e)
@bot.command()
async def cyber(ctx, *, texto=None):
 if texto is None:
  texto = ""
 e = discord.Embed()
 e.description = texto
 e.colour = 0x9B00FF
 if len(ctx.message.attachments) > 0:
  e.set_image(url=ctx.message.attachments[0].url)
 else:
  em2 = bot.get_emoji(FOTO_CYBER)
  if em2:
   e.set_image(url=em2.url)
  else:
   e.set_image(url="https://cdn.discordapp.com/emojis/1577984971984076823.png")
 e.set_footer(text="Developed by the administration")
 await ctx.send(embed=e)
@bot.command()
async def cyber2(ctx, *, texto=None):
 if texto is None:
  texto = ""
 e = discord.Embed()
 e.description = texto
 e.colour = 0x9B00FF
 e.set_footer(text="Developed by the administration")
 await ctx.send(embed=e)
@bot.command()
async def perfil(ctx):
 member = ctx.author
 try:
  d = member.joined_at.strftime('%d/%m/%Y %H:%M:%S')
 except:
  d = "Nao sei"
 if member.status == discord.Status.online:
  st = "Online"
 elif member.status == discord.Status.idle:
  st = "Ausente"
 elif member.status == discord.Status.dnd:
  st = "Nao Perturbe"
 else:
  st = "Offline"
 cg = cargo_p(member)
 subs = []
 for r in member.roles:
  if r.name == EVERY:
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
 desc = member.mention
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
 e.add_field("INFO", info)
 car = "Obrigado por fazer parte da Divisao."
 car += N
 car += "Sua dedicacao faz a diferenca em cada missao."
 car += N
 car += "Continue assim, honrando a Divisao."
 car += N
 car += N
 car += "VOCE E ESSENCIAL"
 e.add_field("CARREIRA", car)
 e.set_footer(text="CYBER - PERFIL")
 await ctx.send(embed=e)
T = os.getenv("DISCORD_TOKEN")
bot.run(T)
