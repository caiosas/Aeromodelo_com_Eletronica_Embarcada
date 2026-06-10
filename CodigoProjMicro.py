from machine import UART, Pin, PWM
import time
import dht  # 1. IMPORTAR A BIBLIOTECA DHT

# ── LED sempre ligado ─────────────────────────────────────────────────────────
led = Pin(25, Pin.OUT)
led.value(1)

# ── UART / Bluetooth HC-08 (Buffer expandido) ─────────────────────────────────
bt = UART(0, baudrate=9600, tx=Pin(0), rx=Pin(1), rxbuf=512)

# ── INICIALIZAÇÃO DO DHT22 ────────────────────────────────────────────────────
# Altere o número 5 para o pino de dados onde o seu DHT22 está conectado
sensor_dht = dht.DHT22(Pin(5)) 
ultimo_envio_dht = time.ticks_ms()

# ── PWM ──────────────────────────────────────────────────────────────────────
servo_esq = PWM(Pin(2))
servo_dir = PWM(Pin(3))
esc       = PWM(Pin(4))

servo_esq.freq(50)
servo_dir.freq(50)
esc.freq(45)

# ── ESC: 6.0% a 6.4% ──────────────────────────────────────────────────────────
ESC_MIN = int(0.060 * 65535)  # 6.0% — idle
ESC_MAX = int(0.064 * 65535)  # 6.4% — máximo
esc.duty_u16(ESC_MIN)

# ── Servos no neutro ──────────────────────────────────────────────────────────
NEUTRO   = 90
CANVAS_W = 200
CANVAS_H = 200

def servo_duty(angulo):
    angulo = max(0, min(180, angulo))
    us = 500 + (2000 * angulo // 180)
    return int(us * 65535 // 20000)

def esc_duty(pct):
    pct = max(0, min(100, pct))
    return ESC_MIN + int((ESC_MAX - ESC_MIN) * pct // 100)

def aplica_mixing(pitch, roll):
    esq = NEUTRO + pitch + roll
    dir = NEUTRO + pitch - roll
    return max(0, min(180, esq)), max(0, min(180, dir))

servo_esq.duty_u16(servo_duty(NEUTRO))
servo_dir.duty_u16(servo_duty(NEUTRO))

print("Aguardando Bluetooth...")

# ── Parser ────────────────────────────────────────────────────────────────────
buffer = ""

def processa(msg):
    msg = msg.strip()

    if msg.startswith("J:"):
        try:
            partes = msg[2:].split(",")
            px = int(float(partes[0]))
            py = int(float(partes[1]))
            roll  = (px * 180 // CANVAS_W) - 90
            pitch = -((py * 180 // CANVAS_H) - 90)
            esq, dir = aplica_mixing(pitch, roll)
            servo_esq.duty_u16(servo_duty(esq))
            servo_dir.duty_u16(servo_duty(dir))
        except Exception as e:
            print(f"Erro J: {e}")

    elif msg.startswith("E:"):
        try:
            py = int(float(msg[2:]))
            velocidade = (CANVAS_H - py) * 100 // CANVAS_H
            esc.duty_u16(esc_duty(velocidade))
        except Exception as e:
            print(f"Erro E: {e}")

# ── Loop principal ────────────────────────────────────────────────────────────
while True:
    # Leituras Seriais do Bluetooth
    if bt.any():
        dados = bt.read(bt.any()).decode("utf-8", "ignore")
        buffer += dados
        while "\n" in buffer:
            linha, buffer = buffer.split("\n", 1)
            processa(linha)
            
    # LEITURA NÃO-BLOQUEANTE DO DHT22 (Executa a cada 2000 milissegundos)
    agora = time.ticks_ms()
    if time.ticks_diff(agora, ultimo_envio_dht) >= 2000:
        try:
            sensor_dht.measure()
            temp = sensor_dht.temperature()
            umi = sensor_dht.humidity()
            
            # Envia no formato: T:25.4,60.0\n
            bt.write(f"T:{temp},{umi}\n")
        except Exception as e:
            # Se falhar a leitura física, não trava o loop de controle
            print(f"Erro leitura DHT22: {e}")
        
        ultimo_envio_dht = agora

    time.sleep_ms(10)