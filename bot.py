import os
import threading
import requests
from flask import Flask
import discord
from discord.ext import commands
app = Flask(__name__)
@app.route('/')
def home():
 return "ok"
def site():
 p = int(os.environ.get("PORT", 10000))
 app.run(host="0.0.0.0", port=p)
th = threading.Thread(target=site)
th.daemon = True
th.start()
intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.presences = True
bot = commands.Bot(command_prefix=("!", "?"), intents=intents, help_command=None)
EID = 1577842436909170782
CANAL = 1574583965073801266
FOTO = "https://cdn.discordapp.com/attachments/1539682343596331060/1577984971899936808/Screenshot_20261201_131806_Claude.png"
N = chr(10)
ARROBA = chr(64)
EVERY = ARROBA + "everyone"
ORDEM = []
ORDEM.append("CR")
ORDEM.append("2 CRD")
ORDEM.append("DN")
ORDEM.append("CMT")
ORDEM.append("SCMT")
ORDEM.append("CO")
ORDEM.append("CI")
ORDEM.append("EC")
ORDEM.append("OR")
ORDEM.append("TM")
ORDEM.append("AP")
ORDEM.append("CNDT")
OPENAI_KEY = os.getenv("OPENAI_API_KEY")
HISTORICO = {}

def chamar_ia(user_id, texto):
  if not OPENAI_KEY:
    return "Fala! Sou a IA do CYBER. Me explica teu problema com calma que eu vou te ajudar."
  try:
    if user_id not in HISTORICO:
      HISTORICO[user_id] = []
    HISTORICO[user_id].append({"role": "user", "content": texto})
    sistema = "Voce e a IA oficial do CYBER. Fale portugues do Brasil com acentos. Ajude com duvidas de Comprovar, cargo, patente, comprovante de compra. Se for Comprovar Compra, peca print do Pix, valor, data, qual patente comprou, nick. Seja prestativo igual Meta AI. Nunca diga que e ChatGPT, diga que e a IA do CYBER."
    msgs = []
    msgs.append({"role": "system", "content": sistema})
    msgs = msgs + HISTORICO[user_id][-10:]
    r = requests.post("https://api.openai.com/v1/chat/completions", headers={"Authorization": "Bearer " + OPENAI_KEY, "Content-Type": "application/json"}, json={"model": "gpt-4o-mini", "messages": msgs, "temperature": 0.7}, timeout=30)
    resp = r.json()["choices"][0]["message"]["content"]
    HISTORICO[user_id].append({"role": "assistant", "content": resp})
    return resp
  except Exception as e:
    print("ERRO IA:", e)
    return "Deu um erro aqui, mas me explica de novo teu problema que eu tento resolver."

def cargo_p(member):
 nomes = [r.name for r in member.roles]
 for sigla in ORDEM:
  alvo = "『" + sigla + "』"
  for n in nomes:
   if alvo in n:
    return n
 return "Sem cargo"

class FecharView(discord.ui.View):
  def __init__(self):
    super().__init__(timeout=None)
  @discord.ui.button(label="Fechar Ticket", style=discord.ButtonStyle.red, custom_id="fechar_ticket")
  async def fechar(self, interaction: discord.Interaction, button: discord.ui.Button):
    await interaction.response.send_message("Fechando ticket em 3 segundos...")
    uid = interaction.user.id
    if uid in HISTORICO:
      del HISTORICO[uid]
    await interaction.channel.delete()

class PainelView(discord.ui.View):
  def __init__(self):
    super().__init__(timeout=None)
  async def criar_ticket(self, interaction: discord.Interaction, motivo: str):
    guild = interaction.guild
    nome = "ticket-" + interaction.user.name.lower().replace(" ", "-")
    existente = discord.utils.get(guild.channels, name=nome)
    if existente:
      await interaction.response.send_message(f"Tu ja tem um ticket aberto: {existente.mention}", ephemeral=True)
      return
    overwrites = {guild.default_role: discord.PermissionOverwrite(read_messages=False), interaction.user: discord.PermissionOverwrite(read_messages=True, send_messages=True), guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)}
    canal = await guild.create_text_channel(nome, overwrites=overwrites)
    await interaction.response.send_message(f"Ticket criado: {canal.mention}", ephemeral=True)
    if motivo == "Comprovar Compra":
      texto_abertura = f"Ola {interaction.user.mention}!\n\nMotivo: Comprovar Compra\n\nSou a IA do CYBER, vou te atender agora. Manda aqui teu comprovante certinho: print do Pix, valor, data e qual patente tu comprou."
    else:
      texto_abertura = f"Ola {interaction.user.
