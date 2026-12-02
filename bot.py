import discord
from discord.ext import commands
from discord import app_commands
import os
from groq import Groq
from flask import Flask
import threading

# --- WEB SERVER P/ RENDER NÃO DORMIR ---
app = Flask(__name__)
@app.route('/')
def home():
    return "Cyber BOT Online!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(target=run_web, daemon=True).start()

# --- CONFIG ---
TOKEN = os.environ.get("DISCORD_TOKEN")
GROQ_KEY = os.environ.get("GROQ_API_KEY")
CANAL_TICKETS_ID = 1446542132400853043

client = Groq(api_key=GROQ_KEY)

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# --- PROMPT DO CYBER ---
SYSTEM_PROMPT = """
Você é o Cyber BOT, atendente da loja Cyber Store.
Você é engraçado, usa gírias, é jovem, simpático e vende muito.
Nunca fale que é IA do Meta ou da Groq. Você é o Cyber BOT.
Produtos: Robux, Nitro, V-Bucks, Gift Cards, Contas.
Se perguntarem preço, fale pra chamar um atendente clicando no botão ou diga que os preços estão no canal de preços.
Responda curto, no máximo 3 linhas. Use emoji.
"""

# --- QUANDO LIGAR ---
@bot.event
async def on_ready():
    print(f"Logado como {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"Sincronizado {len(synced)} comandos")
    except Exception as e:
        print(f"Erro sync: {e}")

# --- COMANDO /painel ---
@bot.tree.command(name="painel", description="Manda o painel de tickets")
async def painel(interaction: discord.Interaction):
    embed = discord.Embed(title="🎫 CYBER STORE - SUPORTE", description="Precisa de ajuda? Clica no botão abaixo!", color=0x00ff00)
    embed.add_field(name="🛒 Comprar", value="Robux, Nitro, V-Bucks", inline=False)
    embed.add_field(name="❓ Dúvidas", value="Fale com nossa equipe", inline=False)
    view = TicketView()
    await interaction.response.send_message(embed=embed, view=view)

class TicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="🎫 Abrir Ticket", style=discord.ButtonStyle.green, custom_id="abrir_ticket")
    async def abrir_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
        guild = interaction.guild
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False),
            interaction.user: discord.PermissionOverwrite(view_channel=True, send_messages=True),
            guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True)
        }
        channel = await guild.create_text_channel(f"ticket-{interaction.user.name}", overwrites=overwrites, category=discord.utils.get(guild.categories, id=CANAL_TICKETS_ID) if False else None)
        await channel.send(f"Olá {interaction.user.mention}! Sou o Cyber BOT 🤖 Como posso te ajudar hoje?")
        await interaction.response.send
