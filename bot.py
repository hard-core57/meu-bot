            try:
                resposta = await asyncio.wait_for(asyncio.to_thread(perguntar_ia, pergunta), timeout=20)
                await message.reply(f"{message.author.mention} {resposta[:1800]}")
            except Exception as e:
                print(f"ERRO OPENAI: {e}")
                await message.reply(f"{message.author.mention} Deu erro na IA: {str(e)[:500]}")
