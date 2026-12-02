import discord
from discord.ext import commands
import os
from flask import Flask
import threading

app = Flask(__name__)
@app.route('/')
def home():
    return "Cyber BOT Online!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

threading.Thread(target=run_web, daemon=True).start()

TOKEN = os.environ.get("DISCORD_TOKEN")
GROQ_KEY = os.environ.get("GROQ_API_KEY")

print(f"TOKEN existe? {bool(TOKEN)} tamanho: {len(TOKEN) if TOKEN else 0}")
print(f"GROQ existe? {bool(GROQ_KEY)}")

try:
    from groq import Groq
    client = Groq(api_key=GROQ_KEY) if GROQ_KEY else None
    print("Groq OK")
except Exception as e:
    print(f"Erro Groq init: {e}")
    client = None

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

SYSTEM_PROMPT = "Você é o Cyber BOT, atendente da Cyber Store. Engraçado, usa gírias, simpático. Vende Robux, Nitro, V-Bucks. Responda curto, max 3 linhas, com emoji. Nunca diga que é IA."

@bot.event
async def on_ready():
    print(f"Logado como {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"Sincronizado {len(synced)} comandos")
    except Exception as e:
        print(f"Erro sync: {e}")

@bot.tree.command(name="painel", description="Manda o painel de tickets")
async def painel(interaction: discord.Interaction):
    embed = discord.Embed(title="🎫 CYBER STORE - SUPORTE", description="Precisa de ajuda? Clica no botão abaixo!", color=0x00ff00)
    await interaction.response.send_message(embed=embed, view=TicketView())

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
        channel = await guild.create_text_channel(f"ticket-{interaction.user.name}", overwrites=overwrites)
        await channel.send(f"Olá {interaction.user.mention}! Sou o Cyber BOT 🤖 Como posso te ajudar hoje?")
        await interaction.response.send_message(f"Ticket criado: {channel.mention}", ephemeral=True)

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    if message.channel.name.startswith("ticket-") and client:
        try:
            resposta = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": message.content}],
                max_tokens=200, temperature=0.7
            )
            await message.channel.send(resposta.choices[0].message.content)
        except Exception as e:
            print(f"Erro Groq chat: {e}")
            await message.channel.send("Deu um erro na IA, tenta de novo em 1 min. 😅")
    await bot.process_commands(message)

if not TOKEN:
    print("ERRO: DISCORD_TOKEN nao encontrado! Verifique Environment no Render")
    import time
    while True:
        time.sleep(60)
else:
    bot.run(TOKEN)
