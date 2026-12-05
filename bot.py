print("TESTE 1 - COMECOU A RODAR")
import os
print("TESTE 2 - TOKEN EXISTE?", bool(os.getenv("DISCORD_TOKEN")))
print("TESTE 3 - VOU FICAR LIGADO")
import time
while True:
    time.sleep(10)
    print("ainda vivo...")
