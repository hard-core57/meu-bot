import os;
import threading;
from flask import Flask;
import discord;
from discord.ext import commands;
app = Flask(__name__);
@app.route('/') #x
def home():
 return "ok";
def site():
 p = int(os.environ.get("PORT", 10000));
 app.run(host="0.0.0.0", port=p);
th = threading.Thread(target=site);
th.daemon = True;
th.start();
intents = discord.Intents.default();
intents.members = True;
intents.message_content = True;
intents.presences = True;
bot = commands.Bot("!", intents=intents);
EID = 1577842436909170782;
CANAL = 1574583965073801266;
SIGLAS = ["CR","CRD","DN"];
SIGLAS += ["CMT","SCMT","AE"];
SIGLAS += ["STA","CO","CI"];
SIGLAS += ["EC","OR","TM"];
SIGLAS += ["AP","CNDT"];
def cargo_p(member):
 nomes = [r.name for r in member.roles];
 for s in SIGLAS:
  for n in nomes:
   if s in n:
    return n;
 return "Sem cargo";
@bot.event #x
async def on_ready():
 print("on");
@bot.event #x
async def on_member_join(member):
 c = bot.get_channel(CANAL);
 if not c:
  return;
 a = "O membro ";
 a += member.mention;
 t = a + " entrou na Divisão.";
 t += "\n\nSeja bem-vindo, soldado!";
 t += "\nMostre seu potencial!";
 t += "\nCYBER - ENTRADA";
 e = discord.Embed(title="CYBER - ENTRADA");
 e.description = t;
 e.colour = 0x00FF00;
 u = member.display_avatar.url;
 e.set_thumbnail(url=u);
 e.set_footer(text="CYBER - ENTRADA");
 await c.send(embed=e);
@bot.event #x
async def on_member_remove(member):
 c = bot.get_channel(CANAL);
 if not c:
  return;
 a = "O membro ";
 a += member.mention;
 t = a + " saiu da Divisão.";
 t += "\n\nNão aceitamos fracos.";
 t += "\nCYBER - SAÍDA";
 e = discord.Embed(title="CYBER - SAÍDA");
 e.description = t;
 e.colour = 0xFF0000;
 u = member.display_avatar.url;
 e.set_thumbnail(url=u);
 e.set_footer(text="CYBER - SAÍDA");
 await c.send(embed=e);
@bot.command(name="perfil") #x
