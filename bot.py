import discord
from discord.ext import commands
import os, random
from flask import Flask
import threading

# Site pro Render não desligar
app = Flask(__name__)
@app.route('/')
def home(): return "Cyber BOT Online!"
threading.Thread(target=lambda: app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000))), daemon=True).start()

TOKEN = os.environ.get("DISCORD_TOKEN")
GROQ_KEY = os.environ.get("GROQ_API_KEY")

client = None
try:
    from groq import Groq
    if GROQ_KEY:
        client = Groq(api_key=GROQ_KEY)
except Exception as e:
    print(f"Groq off: {e}")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

class TicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="🎫 Abrir Ticket", style=discord.ButtonStyle.green, custom_id="abrir_ticket_persistente")
    async def abrir_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
        guild = interaction.guild
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False),
            interaction.user: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True),
            guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True)
        }
        channel = await guild.create_text_channel(f"ticket-{interaction.user.name}", overwrites=overwrites)
        await channel.send(f"Olá {interaction.user.mention}! Sou o Cyber BOT 🤖\nMe fala o que tu quer: Robux, Nitro ou V-Bucks?")
        await interaction.response.send_message(f"Ticket criado: {channel.mention}", ephemeral=True)

@bot.event
async def on_ready():
    bot.add_view(TicketView())
    print(f"Logado como {bot.user}")
    try:
        await bot.tree.sync()
        print("Comandos sincronizados")
    except Exception as e:
        print(f"Erro sync: {e}")

@bot.tree.command(name="painel", description="Manda o painel de tickets")
async def painel(interaction: discord.Interaction):
    embed = discord.Embed(title="🎫 CYBER STORE - SUPORTE", description="Precisa de ajuda? Clica no botão abaixo!", color=0x00ff00)
    await interaction.response.send_message(embed=embed, view=TicketView())

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    if message.channel.name.startswith("ticket-"):
        texto = message.content.lower()

        if "preco" in texto or "preço" in texto or "valor" in texto or "tabela" in texto:
            await message.channel.send("💎 **TABELA CYBER STORE**\n\n100 Robux - R$ 5\n400 Robux - R$ 18\n1000 Robux - R$ 42\n⚡ Nitro 1 mês - R$ 25\n\nQual tu quer? 😎")
            return
        if "robux" in texto:
            await message.channel.send("Robux é com a gente! 🔥 Quantos tu quer? 100, 400 ou 1000?")
            return
        if "nitro" in texto:
            await message.channel.send("Nitro 1 mês por R$ 25! Quer que eu já separe pra tu? ⚡")
            return
keep_alive()
bot.run(os.getenv("DISCORD_TOKEN"))
