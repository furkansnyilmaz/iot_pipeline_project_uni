import json
import boto3

# DynamoDB'ye bağlanmamızı sağlayan kütüphane
dynamodb = boto3.resource('dynamodb')
# Senin oluşturduğun tablo adı
TABLE_NAME = "MotorTelemetri"
table = dynamodb.Table(TABLE_NAME)

def lambda_handler(event, context):
    # 'event' parametresi, IoT Core'dan gelen JSON verisini taşır.
    try:
        # Gelen veriyi değişkenlere ayırıyoruz
        cihaz_id = event['cihaz_id']
        zaman = event['zaman']
        sicaklik = event['sensorler']['sicaklik']
        titresim = event['sensorler']['titresim']
        
        # DynamoDB'ye kaydetme işlemi
        table.put_item(
            Item={
                'cihaz_id': cihaz_id,
                'zaman': zaman,
                'sicaklik': str(sicaklik), # Sayıları string olarak tutmak daha güvenli olabilir
                'titresim': str(titresim)
            }
        )
        
        print(f"Başarıyla kaydedildi: {cihaz_id} - {zaman}")
        
    except Exception as e:
        print(f"Hata oluştu: {str(e)}")
        
    return {
        'statusCode': 200,
        'body': json.dumps('Veri işlendi!')
    }