import os
import asyncio
import discord
from discord.ext import commands
from flask import Flask
from threading import Thread
from openai import OpenAI

app = Flask('')
@app.route('/')
def home():
    return "Cyber BOT online!"
def run():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
def keep_alive():
    Thread(target=run).start()

TOKEN = os.getenv("DISCORD_TOKEN")
OPENAI_KEY = os.getenv("OPENAI_API_KEY")
client_openai = OpenAI(api_key=OPENAI_KEY) if OPENAI_KEY else None

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.messages = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    bot.add_view(PainelView())
    print(f"Cyber BOT online como {bot.user}")

PROMPT = "Voce e o Cyber BOT, IA de atendimento do Discord. Responda rapido, em no maximo 3 frases curtas, claro e direto, em portugues."

def perguntar_ia(pergunta):
    resp = client_openai.chat.completions.create(model="gpt-4o-mini", max_tokens=400, temperature=0.3, messages=[{"role": "system", "content": PROMPT}, {"role": "user", "content": pergunta}])
    return resp.choices[0].message.content

class PainelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Comprar", style=discord.ButtonStyle.green, emoji="🛒", custom_id="btn_comprar")
    async def comprar(self, interaction: discord.Interaction, button: discord.ui.Button):
        await abrir_ticket(interaction, "comprar")
    @discord.ui.button(label="Duvida de compra", style=discord.ButtonStyle.blurple, emoji="❓", custom_id="btn_duvida")
    async def duvida(self, interaction: discord.Interaction, button: discord.ui.Button):
        await abrir_ticket(interaction, "duvida")

async def abrir_ticket(interaction, tipo):
    guild = interaction.guild
    user = interaction.user
    nome = f"ticket-{user.name}".lower().replace(" ", "-")
    existente = discord.utils.get(guild.text_channels, name=nome)
    if existente:
        await interaction.response.send_message(f"{user.mention} Tu ja tem um ticket: {existente.mention}", ephemeral=True)
        return
    cargo_alto = discord.utils.get(guild.roles, name="Staff") or discord.utils.get(guild.roles, name="Admin")
    overwrites = {
        guild.default_role: discord.PermissionOverwrite(view_channel=False),
        user: discord.PermissionOverwrite(view_channel=True, send_messages=True),
        guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True),
    }
    if cargo_alto:
        overwrites[cargo_alto] = discord.PermissionOverwrite(view_channel=True, send_messages=True)
    canal = await guild.create_text_channel(nome, overwrites=overwrites)
    await interaction.response.send_message(f"{user.mention} Ticket criado: {canal.mention}", ephemeral=True)
    titulo = "Compra" if tipo == "comprar" else "Duvida de compra"
    await canal.send(f"{user.mention} Bom dia! Sou o Cyber BOT e vou te ajudar com **{titulo}**. O que voce precisa?")

@bot.command(name="painel")
async def painel(ctx):
    embed = discord.Embed(title="PAINEL DE ATENDIMENTO - Cyber BOT", description="Escolha uma opcao abaixo para abrir seu ticket:", color=0x00ff00)
    await ctx.send(embed=embed, view=PainelView())

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    if message.content.startswith("!"):
        await bot.process_commands(message)
        return
    if message.channel.name.startswith("ticket-"):
        if not client_openai:
            await message.reply(f"{message.author.mention} Chave da OpenAI nao configurada no Render.")
            return
        pergunta = message.content.strip()
        if not pergunta:
            return
        async with message.channel.typing():
            try:
                resposta = await asyncio.wait_for(asyncio.to_thread(perguntar_ia, pergunta), timeout=20)
                await message.reply(f"{message.author.mention} {resposta[:1800]}")
            except Exception as e:
                print(f"ERRO OPENAI: {e}")
                await message.reply(f"{message.author.mention} Deu erro na IA: {str(e)[:500]}")
        return
    await bot.process_commands(message)

async def main():
    keep_alive()
    await bot.start(TOKEN)

if __name__ == "__main__":
    asyncio.run(main())
