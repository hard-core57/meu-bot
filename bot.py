import discord
from discord.ext import commands
import json
import os
import re
from flask import Flask
from threading import Thread

app = Flask('')
@app.route('/')
def home():
    return "Bot online!"
def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
Thread(target=run_web, daemon=True).start()

intents = discord.Intents.all()
bot = commands.Bot(command_prefix=["!", ";", "?"], intents=intents)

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
        dados[uid] = {"patrulhamentos": 0, "treinos": 0, "tafs": 0, "decoracao": "Sem decoracao ainda."}
        salvar(dados)
    if "tafs" not in dados[uid]:
        dados[uid]["tafs"] = 0
        salvar(dados)
    return dados[uid]

CARGOS_HIERARQUIA = ["CR", "CRD", "DN", "CMT", "SCMT", "AE", "CO", "STA", "CI", "EC", "OR", "TM", "AP", "CNDT"]

def pegar_tag(nome_cargo):
    m = re.search(r"[〔『\[](.*?)[〕』\]]", nome_cargo)
    if m:
        return m.group(1).strip().upper()
    return None

def pegar_cargo_principal(member):
    principais = []
    for cargo in member.roles:
        tag = pegar_tag(cargo.name)
        if tag in CARGOS_HIERARQUIA:
            principais.append(cargo)
    if not principais:
        return "Sem cargo"
    for cargo in principais:
        if pegar_tag(cargo.name) == "CO":
            return cargo.name
    principais.sort(key=lambda c: c.position, reverse=True)
    return principais[0].name

def get_subcargos(member):
    principal = pegar_cargo_principal(member)
    lista = []
    for cargo in member.roles:
        nome = cargo.name
        if nome == "@everyone":
            continue
        if nome == principal:
            continue
        if "-----" in nome or "----" in nome:
            continue
        lista.append(f"• {nome}")
    if len(lista) == 0:
        return "Nenhum subcargo"
    return "\n".join(lista)

@bot.command(name="patrulhamentos", aliases=["patrulhamento"])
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

@bot.command(name="treinos", aliases=["treino"])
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

@bot.command(name="settafs")
async def settafs(ctx, numero: int):
    dados = carregar()
    uid = str(ctx.author.id)
    perfil = pegar_dados(uid)
    perfil["tafs"] = numero
    dados[uid] = perfil
    salvar(dados)
    await ctx.send(f"TAFs atualizado pra **{numero}**! Usa !perfil pra ver.")

@bot.command(name="setdecoracao")
async def setdecoracao(ctx, *, decoracao):
    dados = carregar()
    uid = str(ctx.author.id)
    perfil = pegar_dados(uid)
    perfil["decoracao"] = decoracao
    dados[uid] = perfil
    salvar(dados)
    await ctx.send("Decoracao atualizada! Usa !perfil ou !perfil2 pra ver.")

async def enviar_perfil(ctx, alvo, decorado=False):
    perfil = pegar_dados(alvo.id)
    cargo_principal = pegar_cargo_principal(alvo)
    if alvo.joined_at:
        entrou = alvo.joined_at.strftime("%d/%m/%Y - %H:%M:%S")
    else:
        entrou = "Nao encontrado"
    if decorado:
        titulo = f"PERFIL DECORADO DE {alvo.display_name}"
        cor = discord.Color.purple()
    else:
        titulo = f"PERFIL DE {alvo.display_name}"
        cor = discord.Color.gold()
    embed = discord.Embed(title=titulo, color=cor)
    embed.set_thumbnail(url=alvo.display_avatar.url)
    embed.add_field(name="Nome:", value=alvo.mention, inline=False)
    embed.add_field(name="Cargos:", value=cargo_principal, inline=False)
    embed.add_field(name="Quando entrou:", value=entrou, inline=False)
    embed.add_field(name="TAFs:", value=str(perfil.get("tafs", 0)), inline=False)
    embed.add_field(name="Subcargos:", value=get_subcargos(alvo), inline=False)
    embed.add_field(name="Patrulhamentos:", value=str(perfil["patrulhamentos"]), inline=True)
    embed.add_field(name="Treinos:", value=str(perfil["treinos"]), inline=True)
    # --- DECORACAO AGORA APARECE NOS DOIS ---
    embed.add_field(name="DECORACAO", value=perfil["decoracao"], inline=False)
    if perfil["decoracao"].startswith("http"):
        embed.set_image(url=perfil["decoracao"])
    await ctx.send(embed=embed)
    if decorado:
        painel = discord.Embed(title="PAINEL DE EDICAO - PERFIL2", color=discord.Color.orange())
        painel.description = "Aqui tu edita teu perfil, e tu mesmo que coloca:"
        painel.add_field(name="TAFs:", value=f"Tu ta com **{perfil.get('tafs', 0)}**\nSe tu fez 1, manda:\n`!settafs 1`", inline=False)
        painel.add_field(name="DECORACAO:", value=f"Tu ta com: {perfil['decoracao']}\nPra mudar, manda:\n`!setdecoracao 👍🦸‍♂️👍`", inline=False)
        painel.set_footer(text="Depois usa !perfil2 de novo pra ver como ficou")
        await ctx.send(embed=painel)

@bot.command(name="perfil")
async def perfil(ctx, membro: discord.Member = None):
    alvo = membro or ctx.author
    await enviar_perfil(ctx, alvo, decorado=False)

@bot.command(name="perfil2")
async def perfil2(ctx, membro: discord.Member = None):
    alvo = membro or ctx.author
    await enviar_perfil(ctx, alvo, decorado=True)

bot.run(os.getenv("DISCORD_TOKEN"))
