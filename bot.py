import discord
from discord.ext import commands
import os
from flask import Flask
import threading

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot online!"
def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
threading.Thread(target=run_flask, daemon=True).start()

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="?", intents=intents)
TOKEN = os.getenv("TOKEN")

class PatenteModal(discord.ui.Modal, title="Solicitar Patente"):
    nome = discord.ui.TextInput(label="Seu nick no jogo", placeholder="Ex: Marcos")
    motivo = discord.ui.TextInput(label="Por que voce merece?", style=discord.TextStyle.paragraph, placeholder="Explica aqui...")
    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.send_message(f"✅ Patente solicitada por **{self.nome.value}**!\nMotivo: {self.motivo.value}", ephemeral=True)

class PainelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Solicitar Patente", style=discord.ButtonStyle.primary, emoji="📜")
    async def solicitar(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(PatenteModal())

@bot.command()
async def painel(ctx):
    embed = discord.Embed(title="📜 Solicitar Patente", description="Clique no botao abaixo para solicitar sua patente!", color=discord.Color.blue())
    await ctx.send(embed=embed, view=PainelView())

@bot.command()
async def cyber(ctx, *, f=None):
    try: await ctx.message.delete()
    except: pass
    e = discord.Embed()
    e.title = "Developed by the administrator"
    e.description = f if f else "bom dia galera"
    e.colour = 0x9400D3
    e.set_footer(text="Developed by the administrator")
    await ctx.send(embed=e)

@bot.command()
async def cyber2(ctx, *, f=None):
    try: await ctx.message.delete()
    except: pass
    e = discord.Embed()
    e.title = "Developed by the administrator"
    e.description = f if f else "bom dia galera"
    e.colour = 0x9400D3
    e.set_footer(text="Developed by the administrator")
    await ctx.send(embed=e)

@bot.event
async def on_ready():
    print(f"LOGADO COMO {bot.user}")

bot.run(TOKEN)
