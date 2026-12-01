import discord
from discord.ext import commands
import os
import asyncio
import requests
from datetime import datetime, timezone, timedelta
from flask import Flask
import threading

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot online!"
def run_web():
    app.run(host='0.0.0.0', port=10000)
threading.Thread(target=run_web, daemon=True).start()

TOKEN = os.getenv("TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="?", intents=intents)

CARGO_ANALISTA_ID = 1539682206576943155
CATEGORIA_TICKET_ID = 123456789012345678
CARGOS_ALTOS_IDS = [1539682206576943155]

FOTO_CYBER = "https://cdn.discordapp.com/attachments/1577306185390887036/1577358360200745051/Screenshot_20261201_131806_Claude.png?ex=6b1044f2&is=6b0ef372&hm=195a2a911c138eae8698d096f7af30938a83a7e352be4bb9a8f2c961d6ff84e3&"
FOTO_PAINEL = "https://cdn.discordapp.com/attachments/1539682343596331060/1577414031789133975/Screenshot_20261201_165902_Google.jpg?ex=6b1078cc&is=6b0f272c&hm=306d9747713f8a52ac3c9997fa6d9f4489fb00e4e7f3ba4c1f4af255a93d32ab&"

def saudacao():
    agora = datetime.now(timezone(timedelta(hours=-3)))
    hora = agora.hour
    if 5 <= hora < 12:
        return "Bom dia"
    elif 12 <= hora < 18:
        return "Boa tarde"
    else:
        return "Boa noite"

def perguntar_ia(pergunta):
    sistema = 'Voce e um atendente educado de Discord de um servidor de patente. Responda em portugues, curto e claro. Ajude com patente, compra, Nick, Roblox e duvidas gerais.'
    r = requests.post(
        'https://api.groq.com/openai/v1/chat/completions',
        headers={'Authorization': 'Bearer ' + str(GROQ_API_KEY), 'Content-Type': 'application/json'},
        json={
            'model': 'llama-3.3-70b-versatile',
            'messages': [
                {'role': 'system', 'content': sistema},
                {'role': 'user', 'content': pergunta}
            ]
        },
        timeout=30
    )
    return r.json()['choices'][0]['message']['content']

@bot.event
async def on_ready():
    print(f"LOGADO COMO {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    # IA responde em todo ticket e quando marcarem o bot
    if message.channel.name.startswith("ticket-") or bot.user.mentioned_in(message):
        pergunta = message.content.replace(f"<@{bot.user.id}>", "").strip()
        if pergunta and not pergunta.startswith("?"):
            try:
                resposta = perguntar_ia(pergunta)
                await message.channel.send(resposta[:2000])
            except Exception as e:
                print(e)
    await bot.process_commands(message)

@bot.command()
async def cyber(ctx, *, f=None):
    try: await ctx.message.delete()
    except: pass
    e = discord.Embed()
    e.description = f or "bom dia galera"
    e.colour = 0x9400D3
    e.set_image(url=FOTO_CYBER)
    e.set_footer(text="Developed by the administration")
    await ctx.send(embed=e)

@bot.command()
async def cyber2(ctx, *, f=None):
    try: await ctx.message.delete()
    except: pass
    e = discord.Embed()
    e.description = f or "bom dia galera"
    e.colour = 0x9400D3
    e.set_footer(text="Developed by the administration")
    await ctx.send(embed=e)

class FecharView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Fechar Ticket", style=discord.ButtonStyle.red, emoji="🔒")
    async def fechar(self, interaction: discord.Interaction, button: discord.ui.Button):
        cargo_permitido = interaction.guild.get_role(CARGO_ANALISTA_ID)
        if cargo_permitido not in interaction.user.roles:
            await interaction.response.send_message("Você não possui permissão para fechar este ticket.", ephemeral=True)
            return
        await interaction.response.send_message("Ticket será fechado em 5 segundos...")
        await asyncio.sleep(5)
        await interaction.channel.delete()

class PainelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Solicitar Patente", style=discord.ButtonStyle.blurple, emoji="💰")
    async def abrir(self, interaction: discord.Interaction, button: discord.ui.Button):
        guild = interaction.guild
        categoria = guild.get_channel(CATEGORIA_TICKET_ID)
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False),
            interaction.user: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True),
            guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True)
        }
        for cargo_id in CARGOS_ALTOS_IDS:
            cargo = guild.get_role(cargo_id)
            if cargo:
                overwrites[cargo] = discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True)
        canal = await guild.create_text_channel(f"ticket-{interaction.user.name}", category=categoria, overwrites=overwrites)
        await interaction.response.send_message(f"Ticket criado com sucesso! Dirija-se ao canal {canal.mention}", ephemeral=True)
        s = saudacao()
        await canal.send(f"{s}, {interaction.user.mention}. Seja bem-vindo ao atendimento.")
        await canal.send(f"{s}! Eu sou a IA do atendimento. Pode mandar sua duvida que eu respondo na hora.")
        await canal.send("Para encerrar o atendimento, a administração pode utilizar o botão abaixo.", view=FecharView())

@bot.command()
async def painel(ctx):
    e = discord.Embed()
    e.title = "Atendimento - Solicitação de Patente"
    e.description = "Para solicitar a sua patente, clique no botão abaixo para abrir um ticket.\n\nO atendimento é privado e somente você e a administração terão acesso."
    e.colour = 0x9400D3
    e.set_image(url=FOTO_PAINEL)
    e.set_footer(text="Developed by the administration")
    await ctx.send(embed=e, view=PainelView())

bot.run(TOKEN)
