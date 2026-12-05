import discord
from discord.ext import commands
import json
import os
import re
from flask import Flask
from threading import Thread

# PARTE QUE O RENDER PEDE - deixa isso aqui no topo, não apaga
app = Flask('')
@app.route('/')
def home():
    return "Bot online!"
def run_web():
    port = int(os.environ.get("PORT", 10000))
    print(f"Ligando site na porta {port}")
    app.run(host="0.0.0.0", port=port)
Thread(target=run_web, daemon=True).start()
print("Site ligado, agora vou ligar o bot...")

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
        dados[uid] = {"patrulhamentos": 0, "treinos": 0, "tafs": 0, "medalhas": 0, "decoracao": "Sem decoração ainda."}
        salvar(dados)
    if "tafs" not in dados[uid]:
        dados[uid]["tafs"] = 0
    if "medalhas" not in dados[uid]:
        dados[uid]["medalhas"] = 0
        salvar(dados)
    return dados[uid]

# CARGOS PRINCIPAIS - Alto Escalão e STA NÃO estão aqui, são subcargos / importâncias
MAPA_CARGOS = {
    "CR": "CR",
    "CRD": "2° CRD",
    "DN": "DN",
    "CMT": "CMT",
    "SCMT": "SCMT",
    "CO": "Chefe de Operações",
    "CI": "Coordenador de Intelig",
    "AE": "Analista Estratégico",
    "EC": "Especialista em Cript",
    "OR": "Operador de Rede",
    "TM": "Técnico de Monitora",
    "AP": "Aprendiz",
    "CNDT": "Candidato",
}

# MEDALHAS
MEDALHAS_LISTA = [
    "Mérito do Comandante",
    "Mérito do Subcomandante",
    "Medalha Alto Escalão",
    "Medalha de Rei dos TAFs",
    "Medalha de Veterano",
    "Medalha de Instrutor",
    "Medalha de Dedicação",
    "Medalha de Destaque",
    "Medalha de Disciplina",
    "Medalha de Liderança",
    "Medalha de Atividade",
]

# IMPORTÂNCIAS
IMPORTANCIAS_LISTA = [
    "Alto Escalão",
    "Alto Comando",
]

def pegar_tag(nome_cargo):
    m = re.search(r"[〔『\[](.*?)[〕』\]]", nome_cargo)
    if m:
        return m.group(1).strip().upper()
    return None

def pegar_cargo_principal(member):
    principais = []
    for cargo in member.roles:
        tag = pegar_tag(cargo.name)
        nome_lower = cargo.name.lower()
        achou = None
        if tag in MAPA_CARGOS:
            achou = cargo
        else:
            for sigla, nome_completo in MAPA_CARGOS.items():
                if nome_completo.lower() in nome_lower:
                    achou = cargo
                    break
        if achou:
            principais.append(achou)
    if not principais:
        return "Sem cargo"
    for cargo in principais:
        if pegar_tag(cargo.name) == "CO" or "chefe de operações" in cargo.name.lower():
            return cargo.name
    principais.sort(key=lambda c: c.position, reverse=True)
    return principais[0].name

def eh_medalha(nome):
    for m in MEDALHAS_LISTA:
        if m.lower() in nome.lower():
            return True
    return False

def eh_importancia(nome):
    for m in IMPORTANCIAS_LISTA:
        if m.lower() in nome.lower():
            return True
    return False

def get_medalhas(member):
    lista = []
    for cargo in member.roles:
        nome = cargo.name
        if eh_medalha(nome):
            lista.append(f"🎖️ {nome}")
    if len(lista) == 0:
        return "Nenhuma medalha ainda"
    return "\n".join(lista)

def get_importancias(member):
    lista = []
    for cargo in member.roles:
        nome = cargo.name
        if eh_importancia(nome):
            if eh_medalha(nome):
                continue
            lista.append(f"⭐ {nome}")
    if len(lista) == 0:
        return None
    return "\n".join(lista)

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
        if eh_medalha(nome):
            continue
        if eh_importancia(nome):
            continue
        lista.append(f"• {nome}")
    if len(lista) == 0:
        return "Nenhum subcargo"
    return "\n".join(lista)

@bot.command(name="patrulhamentos", aliases=["patrulhamento"])
async def patrulhamentos(ctx, *, texto="Sem descrição"):
    dados = carregar()
    uid = str(ctx.author.id)
    perfil = pegar_dados(uid)
    perfil["patrulhamentos"] += 1
    dados[uid] = perfil
    salvar(dados)
    embed = discord.Embed(title="PATRULHAMENTO REGISTRADO", color=discord.Color.green())
    embed.set_author(name=ctx.author.display_name, icon_url=ctx.author.display_avatar.url)
    embed.add_field(name="Por:", value=ctx.author.mention, inline=False)
    embed.add_field(name="Relatório:", value=texto, inline=False)
    embed.add_field(name="Total:", value=f"{perfil['patrulhamentos']} patrulhamentos", inline=False)
    embed.set_thumbnail(url=ctx.author.display_avatar.url)
    await ctx.send(embed=embed)

@bot.command(name="treinos", aliases=["treino"])
async def treinos(ctx, *, texto="Sem descrição"):
    dados = carregar()
    uid = str(ctx.author.id)
    perfil = pegar_dados(uid)
    perfil["treinos"] += 1
    dados[uid] = perfil
    salvar(dados)
    embed = discord.Embed(title="TREINO REGISTRADO", color=discord.Color.blue())
    embed.set_author(name=ctx.author.display_name, icon_url=ctx.author.display_avatar.url)
    embed.add_field(name="Por:", value=ctx.author.mention, inline=False)
    embed.add_field(name="Relatório:", value=texto, inline=False)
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

@bot.command(name="setmedalhas")
async def setmedalhas(ctx, numero: int):
    dados = carregar()
    uid = str(ctx.author.id)
    perfil = pegar_dados(uid)
    perfil["medalhas"] = numero
    dados[uid] = perfil
    salvar(dados)
    await ctx.send(f"Medalhas atualizadas pra **{numero}**! Usa !perfil pra ver.")

@bot.command(name="setdecoracao")
async def setdecoracao(ctx, *, decoracao):
    dados = carregar()
    uid = str(ctx.author.id)
    perfil = pegar_dados(uid)
    perfil["decoracao"] = decoracao
    dados[uid] = perfil
    salvar(dados)
    await ctx.send("Decoração atualizada! Usa !perfil ou !perfil2 pra ver.")

async def enviar_perfil(ctx, alvo, decorado=False):
    perfil = pegar_dados(alvo.id)
    cargo_principal = pegar_cargo_principal(alvo)
    if alvo.joined_at:
        entrou = alvo.joined_at.strftime("%d/%m/%Y - %H:%M:%S")
    else:
        entrou = "Não encontrado"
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
    importancias = get_importancias(alvo)
    if importancias:
        embed.add_field(name="⭐ IMPORTÂNCIAS:", value=importancias, inline=False)
    embed.add_field(name="Patrulhamentos:", value=str(perfil["patrulhamentos"]), inline=True)
    embed.add_field(name="Treinos:", value=str(perfil["treinos"]), inline=True)
    embed.add_field(name="🎖️ Medalhas:", value=get_medalhas(alvo), inline=False)
    embed.add_field(name="DECORAÇÃO", value=perfil["decoracao"], inline=False)
    if perfil["decoracao"].startswith("http"):
        embed.set_image(url=perfil["decoracao"])
    await ctx.send(embed=embed)
    if decorado:
        painel = discord.Embed(title="PAINEL DE EDIÇÃO - PERFIL2", color=discord.Color.orange())
        painel.description = "Aqui tu edita teu perfil, e tu mesmo que coloca:"
        painel.add_field(name="TAFs:", value=f"Tu tá com **{perfil.get('tafs', 0)}**\nSe tu fez 1, manda:\n`!settafs 1`", inline=False)
        painel.add_field(name="MEDALHAS:", value=f"Tu tá com **{perfil.get('medalhas', 0)}**\nPra mudar, manda:\n`!setmedalhas 1`", inline=False)
        painel.add_field(name="DECORAÇÃO:", value=f"Tu tá com: {perfil['decoracao']}\nPra mudar, manda:\n`!setdecoracao 👍🦸‍♂️👍`", inline=False)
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

TOKEN = os.getenv("DISCORD_TOKEN")
print("TOKEN achado?", bool(TOKEN))
if not TOKEN:
    print("ERRO: Coloca o DISCORD_TOKEN no Environment do Render")
else:
    bot.run(TOKEN)
