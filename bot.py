import os
import threading
from flask import Flask
import discord
from discord.ext import commands

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot online!"

def rodar_site():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(target=rodar_site, daemon=True).start()

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.presences = True

bot = commands.Bot(command_prefix=["!", "?"], intents=intents)

EMOJI_ID = 1577842436909170782

# ========== CARGOS PRINCIPAIS QUE O BOT TEM QUE IDENTIFICAR ==========
CARGOS_HIERARQUIA = [
    "CR",
    "2° CRD",
    "DN",
    "CMT",
    "SCMT",
    "Alto Escalão",
    "STA",
    "Chefe de Operações",
    "Coordenador de Intelig",
    "Analista Estratégico",
    "Especialista em Cript",
    "Operador de Rede",
    "Técnico de Monitora",
    "Aprendiz",
    "Candidato",
]

def pegar_cargo_principal(member):
    nomes = [r.name for r in member.roles]
    for cargo in CARGOS_HIERARQUIA:
        for nome in nomes:
            if cargo.lower() in nome.lower():
                return nome
    return "Sem cargo"

def pegar_cor_cargo(member):
    nome_principal = pegar_cargo_principal(member)
    for r in member.roles:
        if r.name == nome_principal:
            return r.color if r.color.value != 0 else 0x2B2D31
    return 0x2B2D31

@bot.event
async def on_ready():
    print(f"Bot online como {bot.user}")
    print(f"Emoji achado: {bot.get_emoji(EMOJI_ID)}")

# ========== ENTRADA ==========
@bot.event
async def on_member_join(member):
    canal_id = 1574583965073801266
    canal = bot.get_channel(canal_id)
    if canal:
        embed = discord.Embed(
            title="👉 Entrada Cibernética 👈",
            description=f"""O membro {member.mention} ingressou oficialmente na `Divisão`.

Seja bem-vindo(a) ao sistema. Demonstre seu potencial e honre a Divisão.""",
            color=0x00FF00
        )
        embed.set_author(name="Comando de Defesa Cibernética")
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.set_footer(text="Cyber • Sistema de Entrada")
        await canal.send(embed=embed)

# ========== SAÍDA ==========
@bot.event
async def on_member_remove(member):
    canal_id = 1574583965073801266
    canal = bot.get_channel(canal_id)
    if canal:
        embed = discord.Embed(
            title="👈 Saída Cibernética 👈",
            description=f"""O membro {member.mention} se retirou oficialmente da `Divisão`.

Teria sido uma retirada estratégica, ou apenas um ato de covardia?

Reconhecemos que nem todos possuem o potencial necessário para servir a algo maior. Desejamos-lhe uma ótima trajetória em sua carreira. Entretanto, certifique-se de não retornar.

Infelizmente, não
