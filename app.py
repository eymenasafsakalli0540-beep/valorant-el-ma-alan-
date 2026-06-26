from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Skorları geçici olarak tutacağımız hafıza listesi
skor_tablosu = []

@app.route('/')
def ana_sayfa():
    # HTML dosyamızı tarayıcıya gönderir
    return render_template('index.html')

@app.route('/api/skor-kaydet', methods=['POST'])
def skor_kaydet():
    veri = request.json
    oyuncu_adi = veri.get('oyuncu', 'Ajan')
    skor = veri.get('skor', 0)
    
    skor_tablosu.append({"oyuncu": oyuncu_adi, "skor": skor})
    # Skorları en yüksekten en düşüğe sırala ve ilk 5'i döndür
    skor_tablosu.sort(key=lambda x: x['skor'], reverse=True)
    
    return jsonify({"durum": "başarılı", "liderlik_tablosu": skor_tablosu[:5]})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
