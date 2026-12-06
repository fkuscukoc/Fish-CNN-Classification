# Fish-CNN-Classification

## 1. Projenin Konusu ve Amacı

Bu proje, derin öğrenme yöntemleri kullanılarak balık ve
deniz ürünleri görüntülerinin sınıflandırılması amacıyla
geliştirilmiştir.

## 2. Kullanılan Modeller

- Deep CNN
- Transfer Learning - MobileNetV2
- LSTM (Long Short-Term Memory)
- VAE (Variational Autoencoder)

İlk üç model sınıflandırma, VAE modeli ise görüntülerin
yeniden oluşturulması amacıyla kullanılmıştır.

## 3. Veri Seti ve Sınıflar

- Black Sea Sprat
- Gilt Head Bream
- Horse Mackerel
- Red Mullet
- Red Sea Bream
- Sea Bass
- Shrimp
- Striped Red Mullet
- Trout

## 4. Kullanılan Teknolojiler

- Python
- TensorFlow
- Keras
- NumPy
- Pillow
- Google Colab
- Streamlit
- Docker
- GitHub

## 5. Proje Dosyaları

| Dosya | Açıklama |
|---|---|
| app.py | Streamlit uygulaması |
| requirements.txt | Gerekli kütüphaneler |
| class_names.json | Sınıf isimleri |
| fish_deep_model.keras | Deep CNN modeli |
| fish_transfer_model.keras | MobileNetV2 modeli |
| fish_lstm_model.keras | LSTM modeli |
| fish_vae_model.keras | VAE modeli |
| README.md | Proje açıklaması |

## 6. Yerel Ortamda Çalıştırma

    pip install -r requirements.txt
    streamlit run app.py

## 7. Uygulamanın Yayınlanma Durumu

Eğitilen modeller kaydedilmiş, Streamlit uygulama kodu
hazırlanmış ve proje dosyaları GitHub ortamına yüklenmiştir.

Hugging Face üzerinde Docker tabanlı yayınlama denenmiş
ancak ücretli abonelik gereksinimiyle karşılaşılmıştır.

Alternatif olarak Streamlit Community Cloud kullanılmış,
ancak bağımlılıkların kurulumu sırasında hata alınmıştır.

Bu nedenle uygulamanın çevrimiçi yayınlanması
tamamlanamamıştır. Yerel uygulamanın uçtan uca çalışması
ayrıca doğrulanmalıdır.

## 8. Kaynaklar

- [Keras Applications](https://keras.io/api/applications/)
- [TensorFlow](https://www.tensorflow.org/)
- [Streamlit](https://docs.streamlit.io/)

---

**Hazırlayan:** Fatma Kuşçu Koç

**Yıl:** 2026
