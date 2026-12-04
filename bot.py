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
    return "Bot online!"
def run():
    app.run(host='0.0.0.0', port=8080)
def keep_alive():
    Thread(target=run).start()

TOKEN = os.getenv("DISCORD_TOKEN")
OPENAI_KEY = os.getenv("OPENAI_API_KEY")
print(f"TOKEN ENCONTRADO: {'SIM' if TOKEN else 'NAO'}")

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
    print(f"Bot online como {bot.user}")

PROMPT = "Voce e a IA de atendimento do Discord. Responda rapido, em no maximo 3 frases curtas, claro e direto, em portugues. Se for comprovante de compra: analise valor, data, hora, nome, codigo do PIX e sinais de edicao. Diga se parece VERDADEIRO ou FALSO e o motivo."

def perguntar_ia(pergunta):
    resp = client_openai.chat.completions.create(model="gpt-4o-mini", max_tokens=400, temperature=0.3, messages=[{"role": "system", "content": PROMPT}, {"role": "user", "content": pergunta}])
    return resp.choices[0].message.content

# --- PAINEL COM 2 BOTOES ---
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
    # So membro + cargo alto + bot veem
    cargo_alto = discord.utils.get(guild.roles, name="Staff")
    if not cargo_alto:
        cargo_alto = discord.utils.get(guild.roles, name="Admin")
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
    await canal.send(f"{user.mention} Bom dia! Sou a IA e estou aqui para te ajudar com **{titulo}**. O que voce precisa?")

@bot.command(name="painel")
async def painel(ctx):
    embed = discord.Embed(title="PAINEL DE ATENDIMENTO", description="Escolha uma opcao abaixo para abrir seu ticket:", color=0x00ff00)
    embed.add_field(name="🛒 Comprar", value="Quer comprar algo", inline=True)
    embed.add_field(name="❓ Duvida de compra", value="Tem duvida sobre uma compra", inline=True)
    await ctx.send(embed=embed, view=PainelView())

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    # Se for comando, processa e sai
    if message.content.startswith("!"):
        await bot.process_commands(message)
        return
    # IA atende sozinha DENTRO do ticket
    if message.channel.name.startswith("ticket-"):
        if not client_openai:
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
                await message.reply(f"{message.author.mention} Deu erro, manda de novo.")
        return
    await bot.process_commands(message)

async def main():
    if not TOKEN:
        print("ERRO: DISCORD_TOKEN nao encontrado!")
        return
    print("Tentando conectar o bot...")
    keep_alive()
    try:
        await bot.start(TOKEN)
    except Exception as e:
        print(f"BOT CAIU: {e}")

if __name__ == "__main__":
    asyncio.run(main())
