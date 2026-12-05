import discord
from discord.ext import commands
import json, os

intents = discord.Intents.all()
bot = commands.Bot(command_prefix=["!", ";"], intents=intents)

# --- BANCO SIMPLES ---
ARQUIVO = "perfis.json"
if not os.path.exists(ARQUIVO):
    with open(ARQUIVO, "w") as f: json.dump({}, f)

def carregar():
    with open(ARQUIVO) as f: return json.load(f)
def salvar(dados):
    with open(ARQUIVO, "w") as f: json.dump(dados, f, indent=4)

def pegar_dados(user_id):
    dados = carregar()
    uid = str(user_id)
    if uid not in dados:
        dados[uid] = {"patrulhamentos": 0, "treinos": 0, "decoracao": "Sem decoração ainda."}
        salvar(dados)
    return dados[uid]

def get_subcargos(member):
    # IDs DOS SUBCARGOS - TROCA PELOS TEUS
    mapa = {
        111111111111111111: "〔ADM-V〕 Administrador de ...",
        222222222222222222: "〔AFEx〕 Afiliados",
        333333333333333333: "〔DPT-ADV〕 Departamento ...",
        444444444444444444: "〔DPT-AV〕 Departamento de...",
        555555555555555555: "〔DPT-PN〕 Departamento de...",
        666666666666666666: "〔DPT-RV〕 Departamento d...",
    }
    lista = []
    for cargo in member.roles:
        if cargo.id in mapa:
            lista.append(mapa[cargo.id])
    return "\n".join(lista) if lista else "Nenhum subcargo"

# --- ;patrulhamentos ---
@bot.command(name="patrulhamentos")
async def patrulhamentos(ctx, *, texto="Sem descrição"):
    dados = carregar()
    uid = str(ctx.author.id)
    perfil = pegar_dados(uid)
    perfil["patrulhamentos"] += 1
    dados[uid] = perfil
    salvar(dados)

    embed = discord.Embed(title="🛡️ PATRULHAMENTO REGISTRADO", color=discord.Color.green())
    embed.set_author(name=ctx.author.display_name, icon_url=ctx.author.display_avatar.url)
    embed.add_field(name="Por:", value=ctx.author.mention, inline=False)
    embed.add_field(name="Relatório:", value=texto, inline=False)
    embed.add_field(name="Total:", value=f"{perfil['patrulhamentos']} patrulhamentos", inline=False)
    embed.set_thumbnail(url=ctx.author.display_avatar.url)
    await ctx.send(embed=embed)

# --- ;treinos ---
@bot.command(name="treinos")
async def treinos(ctx, *, texto="Sem descrição"):
    dados = carregar()
    uid = str(ctx.author.id)
    perfil = pegar_dados(uid)
    perfil["treinos"] += 1
    dados[uid] = perfil
    salvar(dados
