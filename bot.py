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

bot = commands.Bot(command_prefix=("!", "?"), intents=intents)

# --- TICKET ---
class TicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    @discord.ui.button(label="Abrir Ticket", style=discord.ButtonStyle.blurple, emoji="🎫", custom_id="abrir_ticket")
    async def abrir(self, interaction: discord.Interaction, button: discord.ui.Button):
        guild = interaction.guild
        nome = f"ticket-{interaction.user.name}".lower()
        existente = discord.utils.get(guild.text_channels, name=nome)
        if existente:
            await interaction.response.send_message(f"Tu ja tem um ticket: {existente.mention}", ephemeral=True)
            return
        overwrites = {guild.default_role: discord.PermissionOverwrite(view_channel=False), interaction.user: discord.PermissionOverwrite(view_channel=True, send_messages=True), guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True)}
        canal = await guild.create_text_channel(nome, overwrites=overwrites)
        await interaction.response.send_message(f"Ticket criado: {canal.mention}", ephemeral=True)
        await canal.send(f"{interaction.user.mention} Fala ai, o que tu precisa? Um staff vai te atender.")

@bot.command(name="painel")
async def painel(ctx):
    embed = discord.Embed(title="🎫 PAINEL DE TICKETS", description="Clica no botao abaixo para abrir um ticket e falar com a staff.", color=0x00ff00)
    await ctx.send(embed=embed, view=TicketView())

@bot.command(name="cyber2")
async def cyber2(ctx):
    await ctx.send("Cyber BOT online! Me marca que eu respondo com IA. Usa `!painel` para abrir ticket.")

@bot.event
async def on_ready():
    bot.add_view(TicketView())
    print(f"Bot online como {bot.user}")

def perguntar_ia(pergunta):
    resp = client_openai.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "system", "content": "Voce e o Cyber BOT, assistente util e direto no Discord."}, {"role": "user", "content": pergunta}])
    return resp.choices[0].message.content

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    # IA - so quando marca ou DM
    if bot.user in message.mentions or isinstance(message.channel, discord.DMChannel):
        pergunta = message.content.replace(f"<@{bot.user.id}>", "").strip()
        if not pergunta:
            pergunta = "Ola!"
        if not client_openai:
            await message.reply("IA sem chave configurada.")
        else:
            async with message.channel.typing():
                try:
                    resposta = await asyncio.wait_for(asyncio.to_thread(perguntar_ia, pergunta), timeout=30)
                    await message.reply(resposta[:2000])
                except Exception as e:
                    print(f"ERRO OPENAI: {e}")
                    await message.reply("Deu erro na IA, tenta de novo em 10 segundos.")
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
