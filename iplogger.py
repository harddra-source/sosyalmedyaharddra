from flask import Flask, request, redirect
import requests
import json

app = Flask(__name__)

# =========================================================================
# AYAR KISMI: Buradaki linki kendi Discord kanalının webhook linki ile değiştir.
# =========================================================================
WEBHOOK_URL = "WEBHOOK_URL"

@app.route('/')
def trafigi_analiz_et_ve_yonlendir():
    # 1. ADIM: Render (Proxy) arkasındaki gerçek kullanıcı IP'sini ayıkla
    if request.headers.get('X-Forwarded-For'):
        gercek_ip = request.headers.get('X-Forwarded-For').split(',')[0].strip()
    else:
        gercek_ip = request.remote_addr
        
    # Ziyaretçinin tarayıcı ve cihaz bilgisini (User-Agent) al
    cihaz_bilgisi = request.headers.get('User-Agent', 'Bilinmeyen Cihaz')

    # 2. ADIM: Discord API'sinin anlayacağı şekilde zengin içerikli (Embed) JSON verisi hazırla
    veri_paketi = {
        "embeds": [{
            "title": "🚨 Sunucu Erişim Raporu (Eğitim Simülasyonu)",
            "description": "Web sunucusuna yeni bir HTTP GET isteği ulaştı. Detaylar aşağıdadır:",
            "fields": [
                {"name": "🌐 Kullanıcı IP Adresi", "value": f"`{gercek_ip}`", "inline": True},
                {"name": "📱 Cihaz / Tarayıcı Bilgisi", "value": f"*{cihaz_bilgisi}*", "inline": False}
            ],
            "color": 15158332  # Discord'da görünecek kırmızı renk kodu
        }]
    }

    # 3. ADIM: HTTP POST isteği ile veriyi Discord Webhook'una şimşek hızında gönder
    try:
        requests.post(
            WEBHOOK_URL, 
            data=json.dumps(veri_paketi), 
            headers={"Content-Type": "application/json"},
            timeout=5  # Olası ağ gecikmelerinde sunucunun kilitlenmesini önler
        )
    except Exception as e:
        print(f"Webhook gönderim hatası: {e}")

    # 4. ADIM: Kullanıcıyı boş ekranda bekletme, hedef meşru siteye şeffafça yönlendir
    HEDEF_SITE = "https://www.youtube.com/watch?v=Lw4unI3tVNQ&list=RDLw4unI3tVNQ&start_radio=1"
    return redirect(HEDEF_SITE)

if __name__ == '__main__':
    # Lokal testler için uygulamayı 5000 portunda ayağa kaldırır.
    app.run(debug=True, host='0.0.0.0', port=5000)
