import os
import sys
import time

# 1º: Você diz ao Python para olhar na pasta atual
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "iqoptionapi"))

# 2º: Agora que ele sabe onde procurar, você faz o import
from iqoptionapi.stable_api import IQ_Option
email = "allanwavemine@gmail.com"
senha = "0310AllanDelon"

IQ = IQ_Option(email, senha)

print("🔌 Conectando...")
IQ.connect()

# 🔥 GARANTE CONEXÃO REAL
while True:
    if IQ.check_connect():
        break
    print("Reconectando...")
    IQ.connect()
    time.sleep(1)

print("✅ Conectado!")

# 🔥 ESPERA API CARREGAR
print("⏳ Carregando dados da API...")
time.sleep(5)

# 🔥 TROCA CONTA COM SEGURANÇA
try:
    IQ.change_balance("PRACTICE")
except:
    print("⚠️ Falha ao trocar conta, continuando...")

ativo = "EURUSD-OTC"
amount = 2
direction = "call"
duration = 1

# 🔥 PEGA ATIVOS DIGITAIS ABERTOS
print("🔎 Buscando ativos...")
open_time = IQ.get_all_open_time()

ativos_validos = [
    k for k, v in open_time.get('digital', {}).items()
    if v.get('open', False)
]

print("Ativos válidos:", ativos_validos)

if ativo not in ativos_validos:
    print("❌ Ativo fechado ou inválido")
    exit()

# 🔥 PREPARA DIGITAL (ESSENCIAL)
print("📡 Preparando strike list...")
IQ.subscribe_strike_list(ativo, duration)
time.sleep(3)

# 🔥 COMPRA
print("🚀 Entrando...")
status, order_id = IQ.buy_digital_spot(
    ativo, amount, direction, duration
)

if not status:
    print("❌ Ordem não enviada")
    exit()

print(f"✅ Ordem enviada! ID: {order_id}")

# 🔥 RESULTADO (SEM TRAVAR)
timeout = 0
while timeout < 90:

    lucro = IQ.check_win_digital_v2(order_id)

    if isinstance(lucro, (int, float)):
        if lucro > 0:
            print(f"🏆 WIN {lucro}")
        elif lucro == 0:
            print("⚪ EMPATE")
        else:
            print(f"❌ LOSS {lucro}")
        break

    time.sleep(1)
    timeout += 1

if timeout >= 90:
    print("⚠️ Timeout - resultado não retornou")