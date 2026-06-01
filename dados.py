import requests
import serial
import time
from datetime import datetime

# ===== CONFIG =====
PORTA_ARDUINO = "COM3"
BAUDRATE = 9600

LAT = -22.383165415905314
LON = -45.94722794527038
# ==================

arduino = serial.Serial(PORTA_ARDUINO, BAUDRATE)

time.sleep(2)

while True:
    try:

        # API pública de temperatura
        url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={LAT}&longitude={LON}"
            f"&current=temperature_2m"
        )

        resposta = requests.get(url)
        dados = resposta.json()

        temperatura = dados["current"]["temperature_2m"] 

        # Hora atual do PC
        hora = datetime.now().strftime("%H:%M:%S")
        data = datetime.now().strftime("%d/%m")
        # Envia:
        # temperatura|hora
        mensagem = f"{temperatura}|{hora}|{data}\n"
        arduino.write(mensagem.encode())


    except Exception as erro:
        print("Erro:", erro)

    time.sleep(1)