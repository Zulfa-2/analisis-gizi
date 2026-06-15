# -*- coding: utf-8 -*-
from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

try:
    model_stunting = joblib.load('model_knn_stunting.pkl')
    scaler_stunting = joblib.load('sceler_stunting.pkl')
    print("Model stunting berhasil dimuat.")
except Exception as e:
    print(f"Error stunting: {e}")

try:
    model_personality = joblib.load('model_knn_introvert_extrovert.pkl')
    print("Model personality berhasil dimuat.")
except Exception as e:
    print(f"Error personality: {e}")

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/gizi')
def gizi():
    return render_template('gizi.html')

@app.route('/personality')
def personality():
    return render_template('personality.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        umur   = float(request.form['umur'])
        jk_raw = request.form['jenis_kelamin']
        tinggi = float(request.form['tinggi'])
        jk     = 1 if jk_raw == 'laki-laki' else 0

        fitur_scaled = scaler_stunting.transform(np.array([[umur, jk, tinggi]]))
        angka = int(model_stunting.predict(fitur_scaled)[0])

        status_map = {
            0: {
                "label": "Normal",
                "detail": "Selamat! Tinggi badan si Kecil sesuai standar pertumbuhan WHO & Kemenkes RI.",
                "saran": [
                    "Pertahankan asupan protein hewani seperti telur, ikan, ayam minimal 1 porsi per hari.",
                    "Lengkapi dengan sayur dan buah berwarna-warni setiap hari.",
                    "Berikan susu atau produk olahan susu sesuai usia untuk pertumbuhan tulang.",
                    "Rutin timbang dan ukur tinggi badan setiap bulan di Posyandu.",
                    "Pastikan jadwal imunisasi si Kecil lengkap sesuai program pemerintah."
                ],
                "cek": "Tetap pantau pertumbuhan si Kecil setiap bulan di Posyandu atau kunjungi dokter anak."
            },
            1: {
                "label": "Sangat Pendek",
                "detail": "Tinggi badan si Kecil berada sangat di bawah standar WHO & Kemenkes RI. Memerlukan penanganan segera.",
                "saran": [
                    "SEGERA bawa ke dokter anak, Puskesmas, atau RSUD terdekat.",
                    "Tingkatkan asupan protein hewani: telur, ikan, hati ayam, daging minimal 2 porsi per hari.",
                    "Berikan Makanan Tambahan (PMT) yang dianjurkan petugas kesehatan.",
                    "Hindari snack kemasan, minuman manis, dan makanan instan.",
                    "Ikuti program intervensi stunting dari Puskesmas."
                ],
                "cek": "Segera periksakan ke dokter anak atau Puskesmas. Bawa buku KIA/KMS."
            },
            2: {
                "label": "Pendek",
                "detail": "Tinggi badan si Kecil di bawah rata-rata standar WHO & Kemenkes RI. Tanda awal stunting.",
                "saran": [
                    "Perbanyak protein hewani: telur, ikan, ayam, tahu, tempe setiap hari.",
                    "Gunakan panduan Isi Piringku dari Kemenkes RI untuk makanan beragam.",
                    "Waspadai penyakit infeksi berulang (diare, ISPA) yang menghambat pertumbuhan.",
                    "Tanyakan suplementasi zink, zat besi, dan vitamin A ke bidan atau dokter.",
                    "Ukur tinggi badan setiap bulan dan catat di buku KIA."
                ],
                "cek": "Konsultasikan ke bidan desa atau dokter Puskesmas untuk penilaian lebih lanjut."
            },
            3: {
                "label": "Tinggi",
                "detail": "Tinggi badan si Kecil di atas rata-rata standar WHO & Kemenkes RI. Pertanda pertumbuhan baik.",
                "saran": [
                    "Pastikan berat badan proporsional dengan tinggi untuk hindari obesitas.",
                    "Jaga pola makan seimbang, kurangi gula dan lemak jenuh.",
                    "Dukung aktivitas fisik seperti bermain aktif di luar ruangan.",
                    "Tetap berikan susu untuk kepadatan tulang optimal.",
                    "Lakukan pemeriksaan rutin untuk memantau kurva pertumbuhan."
                ],
                "cek": "Kunjungi dokter anak untuk pemeriksaan rutin dan diskusikan pola makan si Kecil."
            }
        }

        d = status_map.get(angka, {"label": str(angka), "detail": "Konsultasikan ke tenaga kesehatan.", "saran": [], "cek": ""})
        return render_template('gizi.html',
            prediction_text=f'Hasil: {d["label"]}',
            detail_text=d["detail"],
            saran_list=d["saran"],
            cek_text=d["cek"]
        )
    except Exception as e:
        return render_template('gizi.html', prediction_text=f'Kesalahan: {str(e)}')


@app.route('/predict_personality', methods=['POST'])
def predict_personality():
    try:
        fitur = np.array([[
            float(request.form['time_alone']),
            1 if request.form['stage_fear'] == 'Ya' else 0,
            float(request.form['social_event_attendance']),
            float(request.form['going_outside']),
            1 if request.form['drained_after_socializing'] == 'Ya' else 0,
            float(request.form['friends_circle_size']),
            float(request.form['post_frequency'])
        ]])

        angka = int(model_personality.predict(fitur)[0])

        # 0 = Ekstrovert, 1 = Introvert
        pmap = {
            0: {
                "label": "Ekstrovert",
                "badge": "KEPRIBADIAN EKSTROVERT",
                "tipe": "ekstrovert",
                "detail": "Kamu adalah seorang ekstrovert! Kamu mendapatkan energi dari interaksi sosial, menikmati keramaian, dan berkembang dalam lingkungan yang dinamis.",
                "ciri": [
                    "Merasa bersemangat dan berenergi setelah bersosialisasi",
                    "Mudah memulai percakapan dan nyaman berbicara di depan umum",
                    "Senang bekerja tim, kolaborasi, dan networking",
                    "Spontan, ekspresif, dan antusias menghadapi hal baru",
                    "Menikmati lingkungan yang ramai dan penuh aktivitas"
                ],
                "tips": "Manfaatkan kemampuan sosialmu untuk membangun jaringan yang kuat. Luangkan juga waktu untuk refleksi diri agar keputusanmu lebih matang."
            },
            1: {
                "label": "Introvert",
                "badge": "KEPRIBADIAN INTROVERT",
                "tipe": "introvert",
                "detail": "Kamu adalah seorang introvert! Kamu mendapatkan energi dari waktu sendiri dan lebih memilih percakapan mendalam dengan sedikit orang.",
                "ciri": [
                    "Merasa isi ulang energi saat sendirian atau di lingkungan tenang",
                    "Lebih nyaman dalam percakapan 1-on-1 atau kelompok kecil",
                    "Cenderung reflektif, pemikir mendalam, dan pendengar yang baik",
                    "Fokus tinggi saat mengerjakan sesuatu sendirian",
                    "Perlu waktu untuk memproses informasi sebelum merespons"
                ],
                "tips": "Introvert bukanlah kelemahan. Banyak pemimpin hebat adalah introvert. Kenali batasan energi sosialmu dan jadwalkan waktu recharge secara rutin."
            }
        }

        h = pmap.get(angka, {"label": "Tidak diketahui", "badge": "HASIL", "tipe": "", "detail": "Tidak dapat diidentifikasi.", "ciri": [], "tips": ""})
        return render_template('personality.html',
            personality_label=h["label"],
            personality_badge=h["badge"],
            personality_tipe=h["tipe"],
            personality_detail=h["detail"],
            personality_ciri=h["ciri"],
            personality_tips=h["tips"]
        )
    except Exception as e:
        return render_template('personality.html', personality_label="Error", personality_detail=str(e))


if __name__ == "__main__":
    app.run(debug=True)