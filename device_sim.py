import time
import json
import random
import paho.mqtt.client as mqtt
import os

# AWS IoT Core Bağlantı Ayarları (Bunları AWS Konsolundan alacağız)
AWS_ENDPOINT = "a2o89a6nnfjgqs-ats.iot.eu-north-1.amazonaws.com"
CLIENT_ID = "EndustriyelMotor_01"
TOPIC = "fabrika/motorlar/motor1/telemetri"

# Sertifika Dosyalarının Yolları (AWS'ten indireceğiz)
CA_PATH = os.path.join("certs", "AmazonRootCA1.pem")
CERT_PATH = os.path.join("certs", "2f074a31df4afdd672d6940cc0b01c375892a1b8d2820063d74dd0ec3d2d6646-certificate.pem.crt")
KEY_PATH = os.path.join("certs", "2f074a31df4afdd672d6940cc0b01c375892a1b8d2820063d74dd0ec3d2d6646-private.pem.key")

# MQTT İstemcisini (Client) oluştur ve AWS'e bağlanmak için ayarla
client = mqtt.Client(client_id=CLIENT_ID)

# Güvenli bağlantı için TLS/SSL sertifikalarını yükle
client.tls_set(ca_certs=CA_PATH, certfile=CERT_PATH, keyfile=KEY_PATH)

# AWS Endpoint'ine bağlan (TLS aktifleşince port 8883 olacak)
client.connect(AWS_ENDPOINT, port=8883)

client.loop_start()
print(f"[{CLIENT_ID}] Cihaz simülasyonu başlatıldı. Veri üretiliyor...")

try:
    while True:
        # 1. Anlık Verileri Simüle Et (Sahte Veri Üretimi)
        anlik_sicaklik = round(random.uniform(60.0, 95.0), 2)  # 60 ile 95 derece arası
        anlik_titresim = round(random.uniform(1.0, 5.0), 2)    # 1 ile 5 arası titreşim
        zaman_damgasi = int(time.time())

        # 2. Veriyi JSON Formatına Çevir
        payload = {
            "cihaz_id": CLIENT_ID,
            "zaman": zaman_damgasi,
            "sensorler": {
                "sicaklik": anlik_sicaklik,
                "titresim": anlik_titresim
            }
        }
        json_verisi = json.dumps(payload)

        # 3. Veriyi AWS'e Gönder (Şimdilik sadece ekrana yazdırıyoruz)
        client.publish(TOPIC, json_verisi, qos=1)
        
        # Eğer sıcaklık 85'i geçerse terminalde kırmızı/uyarı şeklinde gösterelim
        if anlik_sicaklik > 85.0:
            print(f"⚠️ DİKKAT YÜKSEK SICAKLIK! Gönderilen Veri: {json_verisi}")
        else:
            print(f"Normal Gönderim: {json_verisi}")

        # Saniyede 1 kez veri gönder
        time.sleep(1)

except KeyboardInterrupt:
    print("\nSimülasyon kullanıcı tarafından durduruldu.")
    client.disconnect()