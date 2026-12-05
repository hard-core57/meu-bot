import discord
from discord.ext import commands
import json
import os
from flask import Flask
from threading import Thread

# --- Keep Alive pro Render Web Service ---
app = Flask('')

@app.route('/')
def home():
    return "Bot online!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

Thread(target=run_web, daemon=True).start()
# -----------------------------------------

intents = discord.Intents.all()
bot = commands.Bot(command_prefix=["!", ";"], intents=intents)

ARQUIVO = "perfis.json"

if not os.path.exists(ARQUIVO):
    with open(ARQUIVO, "w") as f:
        json.dump({}, f)

def carregar():
    with open(ARQUIVO) as f:
        return json.load(f)

def salvar(dados):
    with open(ARQUIVO, "w") as f:
        json.dump(dados, f, indent=4)

def pegar_dados(user_id):
    dados = carregar()
    uid = str(user_id)
    if uid not in dados:
        dados[uid] = {"patrulhamentos": 0, "treinos": 0, "decoracao": "Sem decoracao ainda."}
        salvar(dados)
    return dados[uid]

def get_subcargos(member):
    mapa = {
        111111111111111111: "ADM-V Administrador",
        222222222222222222: "AFEx Afiliados",
        333333333333333333: "DPT-ADV Departamento",
        444444444444444444: "DPT-AV Departamento",
        555555555555555555: "DPT-PN Departamento",
        666666666666666666: "DPT-RV Departamento",
    }
    lista = []
    for cargo in member.roles:
        if cargo.id in mapa:
            lista.append(mapa[cargo.id])
    if len(lista) == 0:
        return "Nenhum subcargo"
    return "\n".join(lista)

@bot.command(name="patrulhamentos")
async def patrulhamentos(ctx, *, texto="Sem descricao"):
    dados = carregar()
    uid = str(ctx.author.id)
    perfil = pegar_dados(uid)
    perfil["patrulhamentos"] += 1
    dados[uid] = perfil
    salvar(dados)

    embed = discord.Embed(title="PATRULHAMENTO REGISTRADO", color=discord.Color.green())
    embed.set_author(name=ctx.author.display_name, icon_url=ctx.author.display_avatar.url)
    embed.add_field(name="Por:", value=ctx.author.mention, inline=False)
    embed.add_field(name="Relatorio:", value=texto, inline=False)
    embed.add_field(name="Total:", value=f"{perfil['patrulhamentos']} patrulhamentos", inline=False)
    embed.set_thumbnail(url=ctx.author.display_avatar.url)
    await ctx.send(embed=embed)

@bot.command(name="treinos")
async def treinos(ctx, *, texto="Sem descricao"):
    dados = carregar()
    uid = str(ctx.author.id)
    perfil = pegar_dados(uid)
    perfil["treinos"] += 1
    dados[uid] = perfil
    salvar(dados)

    embed = discord.Embed(title="TREINO REGISTRADO", color=discord.Color.blue())
    embed.set_author(name=ctx.author.display_name, icon_url=ctx.author.display_avatar.url)
    embed.add_field(name="Por:", value=ctx.author.mention, inline=False)
    embed.add_field(name="Relatorio:", value=texto, inline=False)
    embed.add_field(name="Total:", value=f"{perfil['treinos']} treinos", inline=False)
    embed.set_thumbnail(url=ctx.author.display_avatar.url)
    await ctx.send(embed=embed)

@bot.command(name="setdecoracao")
async def setdecoracao(ctx, *, decoracao):
    dados = carregar()
    uid = str(ctx.author.id)
    perfil = pegar_dados(uid)
    perfil["decoracao"] = decoracao
    dados[uid] = perfil
    salvar(dados)
    await ctx.send("Decoracao atualizada! Usa !perfil2 pra ver.")

async def enviar_perfil(ctx, alvo, decorado=False):
    perfil = pegar_dados(alvo.id)
    cargos = [c.mention for c in alvo.roles if c.name != "@everyone"]
    if len(cargos) == 0:
        cargos_txt = "Nenhum"
    else:
        cargos_txt = " ".join(cargos)

    if decorado:
        titulo = f"PERFIL DECORADO DE {alvo.display_name}"
        cor = discord.Color.purple()
    else:
        titulo = f"PERFIL DE {alvo.display_name}"
        cor = discord.Color.gold()

    embed = discord.Embed(title=titulo, color=cor)
    embed.set_thumbnail(url=alvo.display_avatar.url)
    embed.add_field(name="Nome:", value=alvo.mention, inline=False)
    embed.add_field(name="Cargos:", value=cargos_txt, inline=False)
    embed.add_field(name="Subcargos:", value=get_subcargos(alvo), inline=False)
    embed.add_field(name="Patrulhamentos:", value=str(perfil["patrulhamentos"]), inline=True)
    embed.add_field(name="Treinos:", value=str(perfil["treinos"]), inline=True)
    if decorado:
        embed.add_field(name="DECORACAO", value=perfil["decoracao"], inline=False)
        if perfil["decoracao"].startswith("http"):
            embed.set_image(url=perfil["decoracao"])
    await ctx.send(embed=embed)

@bot.command(name="perfil")
async def perfil(ctx, membro: discord.Member = None):
    alvo = membro or ctx.author
    await enviar_perfil(ctx, alvo, decorado=False)

@bot.command(name="perfil2")
async def perfil2(ctx, membro: discord.Member = None):
    alvo = membro or ctx.author
    await enviar_perfil(ctx, alvo, decorado=True)

bot.run(os.getenv("DISCORD_TOKEN"))
