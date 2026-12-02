import os
import discord
from discord.ext import commands
from discord import app_commands
from flask import Flask
import threading
from groq import Groq

TOKEN = os.getenv("TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
CATEGORIA_TICKET_ID = 1448061908427501643
CANAL_PAINEL_ID = 1448061920913268835

client_groq = Groq(api_key=GROQ_API_KEY)

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot online!"
def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"LOGADO COMO {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"Sincronizado {len(synced)} comandos")
    except Exception as e:
        print(e)

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    # Aceita qualquer canal que comece com ticket, atendimento, etc.
    nome = getattr(message.channel, "name", "") or ""
    nome = nome.lower()
    if nome.startswith("ticket") or nome.startswith("atendimento") or nome.startswith("🎫"):
        try:
            resposta = client_groq.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "Você é um atendente virtual de uma loja no Discord. Seja educado, rápido e útil."},
                    {"role": "user", "content": message.content}
                ],
                temperature=0.7,
                max_tokens=500
            )
            await message.channel.send(resposta.choices[0].message.content)
        except Exception as e:
            print(f"Erro Groq: {e}")
            await message.channel.send("Deu um erro na IA, tenta de novo em 1 min.")
    await bot.process_commands(message)

@bot.tree.command(name="painel", description="Envia o painel de tickets")
async def painel(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Só admin pode usar.", ephemeral=True)
        return
    embed = discord.Embed(title="🎫 Atendimento", description="Clique no botão abaixo para abrir um ticket.", color=discord.Color.blue())
    view = discord.ui.View(timeout=None)
    botao = discord.ui.Button(label="Abrir Ticket", style=discord.ButtonStyle.green, emoji="🎫", custom_id="abrir_ticket")
    async def abrir_callback(interaction2: discord.Interaction):
        guild = interaction2.guild
        categoria = guild.get_channel(CATEGORIA_TICKET_ID)
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False),
            interaction2.user: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True),
            guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True)
        }
        canal = await guild.create_text_channel(name=f"ticket-{interaction2.user.name}", category=categoria, overwrites=overwrites)
        await interaction2.response.send_message(f"Ticket criado: {canal.mention}", ephemeral=True)
        await canal.send(f"Olá {interaction2.user.mention}! Como posso ajudar?")
    botao.callback = abrir_callback
    view.add_item(botao)
    await interaction.response.send_message(embed=embed, view=view)

threading.Thread(target=run_web, daemon=True).start()
bot.run(TOKEN)
