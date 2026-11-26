import time
import random
import paho.mqtt.client as mqtt

# ====== KONFIGURASI ======
NIM = "2410010051"
BROKER = "broker.hivemq.com"
PORT = 1883

TOPIC_SUHU = f"iot/{NIM}/sensor/suhu"
TOPIC_RELAY = f"iot/{NIM}/aktuator/relay"
TOPIC_PWM = f"iot/{NIM}/aktuator/pwm"

PIN_RELAY = 26   # GPIO relay
PIN_LED = 2      # GPIO LED (PWM)


# ====== CALLBACK ======
def on_connect(client, userdata, flags, reason_code, properties):
    print(f"Terhubung ke broker {BROKER} (kode: {reason_code})")
    client.subscribe([(TOPIC_RELAY, 0), (TOPIC_PWM, 0)])


def on_message(client, userdata, msg):
    pesan = msg.payload.decode().strip()

    if msg.topic == TOPIC_RELAY:
        if pesan.upper() == "ON":
            print(f"<- RELAY ON  | GPIO {PIN_RELAY} = HIGH")
        elif pesan.upper() == "OFF":
            print(f"<- RELAY OFF | GPIO {PIN_RELAY} = LOW")
        else:
            print(f"<- Relay: perintah tidak dikenal: {pesan}")

    elif msg.topic == TOPIC_PWM:
        try:
            nilai = int(float(pesan))
        except ValueError:
            print(f"<- PWM: nilai tidak valid: {pesan}")
            return
        nilai = max(0, min(255, nilai))
        persen = round(nilai / 255 * 100)
        print(f"<- PWM {nilai} | LED GPIO {PIN_LED} kecerahan {persen}%")


# ====== PROGRAM UTAMA ======
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=f"ESP32-{NIM}")
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, 60)
client.loop_start()

print("ESP32 Simulator berjalan... Ctrl+C untuk stop")
try:
    while True:
        suhu = round(random.uniform(25, 32), 1)   # simulasi DHT22
        client.publish(TOPIC_SUHU, str(suhu))
        print(f"-> Publish suhu: {suhu} C")
        time.sleep(3)
except KeyboardInterrupt:
    print("\nSimulator dihentikan")
    client.loop_stop()
    client.disconnect()