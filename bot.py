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
      msg_ja = "Tu ja tem um ticket aberto: " + existente.mention
      await interaction.response.send_message(msg_ja, ephemeral=True)
      return
    overwrites = {guild.default_role: discord.PermissionOverwrite(read_messages=False), interaction.user: discord.PermissionOverwrite(read_messages=True, send_messages=True), guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)}
    canal = await guild.create_text_channel(nome, overwrites=overwrites)
    msg_criado = "Ticket criado: " + canal.mention
    await interaction.response.send_message(msg_criado, ephemeral=True)
    men = interaction.user.mention
    if motivo == "Comprovar Compra":
      texto_abertura = "Ola " + men + N + N
      texto_abertura = texto_abertura + "Motivo: Comprovar Compra" + N + N
      texto_abertura = texto_abertura + "Sou a IA do CYBER, vou te atender agora." + N
      texto_abertura = texto_abertura + "Manda aqui teu comprovante certinho: print do Pix, valor, data e qual patente tu comprou."
    else:
      texto_abertura = "Ola " + men + N + N
      texto_abertura = texto_abertura + "Motivo: Duvida" + N + N
      texto_abertura = texto_abertura + "Sou a IA do CYBER, vou te atender agora." + N
      texto_abertura = texto_abertura + "Me fala tua duvida sobre o sistema de Comprovar que eu ja te explico."
    e = discord.Embed(title="CYBER - Ticket Aberto", description=texto_abertura, colour=0x9B00FF)
    e.set_footer(text="CYBER - Atendimento Automatico")
    await canal.send(embed=e, view=FecharView())
    msg_ia = "O usuario abriu um ticket de " + motivo + ". Cumprimente ele e pergunte o que ele precisa."
    resposta = chamar_ia(interaction.user.id, msg_ia)
    await canal.send(resposta)
  @discord.ui.button(label="Comprovar Compra", style=discord.ButtonStyle.green, custom_id="ticket_comprovar")
  async def comprovar(self, interaction: discord.Interaction, button: discord.ui.Button):
    await self.criar_ticket(interaction, "Comprovar Compra")
  @discord.ui.button(label="Duvida", style=discord.ButtonStyle.red, custom_id="ticket_duvida")
  async def duvida(self, interaction: discord.Interaction, button: discord.ui.Button):
    await self.criar_ticket(interaction, "Duvida")

@bot.event
async def on_ready():
  print("BOT ON:", bot.user)
  bot.add_view(PainelView())
  bot.add_view(FecharView())

@bot.event
async def on_command_error(ctx, error):
  print("ERRO COMANDO:", error)
  try:
    msg_err = "Erro no comando: " + str(error)
    await ctx.send(msg_err)
  except:
    pass

@bot.event
async def on_message(msg):
  if msg.author.bot:
    return
  if msg.channel.name.startswith("ticket-"):
    async with msg.channel.typing():
      resp = chamar_ia(msg.author.id, msg.content)
    await msg.channel.send(resp)
    return
  await bot.process_commands(msg)

@bot.event
async def on_member_join(member):
 c = bot.get_channel(CANAL)
 if not c:
  return
 t = "Comando de Defesa Cibernetica" + N + N
 t = t + "Entrada Cibernetica" + N + N
 t = t + "O membro " + member.mention + " ingressou oficialmente na Divisao." + N + N
 t = t + "Seja bem-vindo(a) ao sistema." + N
 t = t + "Demonstre seu potencial e honre a Divisao."
 e = discord.Embed(title="Comando de Defesa Cibernetica", description=t, colour=0x00FF00)
 e.set_thumbnail(url=member.display_avatar.url)
 e.set_footer(text="Cyber - Sistema de Entrada")
 await c.send(embed=e)

@bot.event
async def on_member_remove(member):
 c = bot.get_channel(CANAL)
 if not c:
  return
 t = "O membro " + member.mention + " saiu da Divisao." + N + N
 t = t + "Nao aceitamos fracos." + N + "CYBER - SAIDA"
 e = discord.Embed(title="CYBER - SAIDA", description=t, colour=0xFF0000)
 e.set_thumbnail(url=member.display_avatar.url)
 e.set_footer(text="CYBER - SAIDA")
 await c.send(embed=e)

@bot.command()
async def painel(ctx):
  desc = "Comprou patente e deseja recebe-la? Apenas abra um ticket de Comprovar Compra e mande as comprovacoes certinho" + N + N
  desc = desc + "Ficou em duvida de como funciona o sistema de Comprovar? Apenas abra um ticket de duvida" + N + N
  desc = desc + "Atendimento feito pela IA do CYBER, uma inteligencia artificial que conclui seu Ticket."
  e = discord.Embed(title="Tickets de Comprovacoes", description=desc, colour=0x00FF00)
  e.set_image(url=FOTO)
  e.set_footer(text="CYBER - Tickets de Comprovacoes")
  await ctx.send(embed=e, view=PainelView())

@bot.command()
async def cyber(ctx, *, texto=None):
 if texto is None:
  texto = ""
 e = discord.Embed(description=texto, colour=0x9B00FF)
 e.set_image(url=FOTO)
 e.set_footer(text="Developed by the administration")
 await ctx.send(embed=e)

@bot.command()
async def cyber2(ctx, *, texto=None):
 if texto is None:
  texto = ""
 e = discord.Embed(description=texto, colour=0x9B00FF)
 e.set_footer(text="Developed by the administration")
 await ctx.send(embed=e)

@bot.command()
async def perfil(ctx):
 member = ctx.author
 try:
  d = member.joined_at.strftime('%d/%m/%Y %H:%M:%S')
 except:
  d = "Nao sei"
 if member.status == discord.Status.online:
  st = "Online"
 elif member.status == discord.Status.idle:
  st = "Ausente"
 elif member.status == discord.Status.dnd:
  st = "Nao Perturbe"
 else:
  st = "Offline"
 cg = cargo_p(member)
 subs = []
 for r in member.roles:
  if r.name == EVERY:
   continue
  if r.name == cg:
   continue
  subs.append(r.name)
 if len(subs) == 0:
  stxt = "Nenhum"
 else:
  stxt = N.join(subs)
 em = bot.get_emoji(EID)
 et = str(em) if em else ""
 titulo = member.display_name + " " + et
 desc = member.mention + N + st + N + cg
 e = discord.Embed(title=titulo, description=desc, colour=0xFFD700)
 e.set_thumbnail(url=member.display_avatar.url)
 info = "Cargo: " + cg + N + "Entrou: " + d + N + "Subs:" + N + stxt
 e.add_field(name="INFO", value=info)
 car = "Obrigado por fazer parte da Divisao." + N
 car = car + "Sua dedicacao faz a diferenca em cada missao." + N
 car = car + "Continue assim, honrando a Divisao." + N + N
 car = car + "VOCE E ESSENCIAL"
 e.add_field(name="CARREIRA", value=car)
 e.set_footer(text="CYBER - PERFIL")
 await ctx.send(embed=e)

T = os.getenv("DISCORD_TOKEN")
bot.run(T)
