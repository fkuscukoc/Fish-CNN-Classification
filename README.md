Fish-CNN-Classification
Projenin Konusu ve Amacı
Bu proje, derin öğrenme yöntemleri kullanılarak balık ve deniz ürünleri görüntülerinin sınıflandırılması amacıyla geliştirilmiştir.
Kullanılan Modeller
- Deep CNN (Convolutional Neural Network)
- Transfer Learning – MobileNetV2
- LSTM (Long Short-Term Memory)
- VAE (Variational Autoencoder)
İlk üç model sınıflandırma, VAE modeli ise görüntülerin yeniden oluşturulması amacıyla kullanılmıştır.
Veri Seti ve Sınıflar
- Black Sea Sprat
- Gilt Head Bream
- Horse Mackerel
- Red Mullet
- Red Sea Bream
- Sea Bass
- Shrimp
- Striped Red Mullet
- Trout
Kullanılan Teknolojiler
Python, TensorFlow, Keras, NumPy, Pillow, Google Colab, Streamlit, Docker ve GitHub.
Proje Dosyaları
Dosya	Açıklama
app.py	Streamlit uygulaması
requirements.txt	Gerekli Python kütüphaneleri
class_names.json	Sınıf isimleri
fish_deep_model.keras	Deep CNN modeli
fish_transfer_model.keras	MobileNetV2 modeli
fish_lstm_model.keras	LSTM modeli
fish_vae_model.keras	VAE modeli
README.md	Proje açıklaması

Uygulamanın Yerel Ortamda Çalıştırılması
pip install -r requirements.txt
streamlit run app.py
Uygulamanın Yayınlanma Durumu
Eğitilen modeller kaydedilmiş, Streamlit uygulama kodu hazırlanmış ve proje dosyaları GitHub ortamına yüklenmiştir.

Hugging Face üzerinde Docker tabanlı yayınlama denenmiş ancak hesapta ücretli abonelik gereksinimiyle karşılaşılmıştır.

Alternatif olarak Streamlit Community Cloud kullanılmış, ancak bağımlılıkların kurulumu sırasında hata alınmıştır. Bu nedenle uygulamanın çevrimiçi yayınlanması tamamlanamamıştır. Yerel uygulamanın uçtan uca çalışması ayrıca doğrulanmalıdır.
Kaynaklar
- Keras Applications
- TensorFlow
- Streamlit
  
Hazırlayan
Fatma Kuşçu Koç

2026
