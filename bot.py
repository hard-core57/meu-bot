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

threading.Thread(target=site, daemon=True).start()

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

# So siglas, sem frase comprida
# pra nao quebrar na copia
SIGLAS = [
    "CR",
    "CRD",
    "DN",
    "CMT",
    "SCMT",
    "AE",
    "STA",
    "CO",
    "CI",
    "EC",
    "OR",
    "TM",
    "AP",
    "CNDT",
]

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
    b = "entrou na Divisao."
    t = a + " " + b
    e = discord.Embed(
        title="Entrada",
        description=t,
        color=0x00FF00
    )
    e.set_thumbnail(url=member.display_avatar.url)
    await c.send(embed=e)

@bot.event
async def on_member_remove(member):
    c = bot.get_channel(CANAL)
    if not c:
        return
    a = "O membro " + member.mention
    b = "saiu da Divisao."
    t = a + " " + b
    e = discord.Embed(
        title="Saida",
        description=t,
        color=0xFF0000
    )
    e.set_thumbnail(url=member.display_avatar.url)
    await c.send(embed=e)

@bot.command(name="perfil")
async def perfil(ctx, member=None):
    if member is None:
        member = ctx.author
    d = member.joined_at.strftime('%d/%m/%Y')
    if member.status == discord.Status.online:
        st = "Online"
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
    titulo = member.display_name + " " + et
    desc = member.mention
    desc += "\n" + st
    desc += "\n" + cg
    e = discord.Embed(
        title=titulo,
        description=desc,
        color=cor_cargo(member)
    )
    e.set_thumbnail(url=member.display_avatar.url)
    info = "Cargo: " + cg
    info += "\nEntrou: " + d
    info += "\nSubs:\n" + stxt
    e.add_field(
        name="Info",
        value=info,
        inline=False
    )
    car = "Medalhas: 1"
    car += "\nObrigado pelo servico!"
    e.add_field(
        name="Carreira",
        value=car,
        inline=False
    )
    await ctx.send(embed=e)

T = os.getenv("DISCORD_TOKEN")
bot.run(T)
