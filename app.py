
import streamlit as st
import tensorflow as tf
import numpy as np
import json
from PIL import Image

@tf.keras.utils.register_keras_serializable()
class Sampling(tf.keras.layers.Layer):

    def call(self, inputs):
        z_mean, z_log_var = inputs

        epsilon = tf.random.normal(
            shape=tf.shape(z_mean)
        )

        z = z_mean + tf.exp(0.5 * z_log_var) * epsilon

        kl_loss = -0.5 * tf.reduce_mean(
            tf.reduce_sum(
                1 + z_log_var
                - tf.square(z_mean)
                - tf.exp(z_log_var),
                axis=1
            )
        )

        self.add_loss(0.001 * kl_loss)

        return z


st.set_page_config(
    page_title="CNN Balık Sınıflandırma",
    page_icon="🐟"
)

st.title("CNN Balık Görüntü Analizi")
st.write("Derin Öğrenme ve Görüntü Sınıflandırma Projesi")

models = {
    "Derin CNN": "fish_deep_model.keras",
    "MobileNetV2": "fish_transfer_model.keras",
    "MobileNetV2 + LSTM": "fish_lstm_model.keras",
    "Generative Model (VAE)": "fish_vae_model.keras"
}

selected_model = st.selectbox(
    "Model seçiniz:",
    list(models.keys())
)

with open("class_names.json", "r") as f:
    class_names = json.load(f)


@st.cache_resource
def load_model(filename):
    return tf.keras.models.load_model(
        filename,
        custom_objects={"Sampling": Sampling},
        compile=False
    )


uploaded_file = st.file_uploader(
    "Balık görüntüsü yükleyiniz:",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(image, caption="Yüklenen Görüntü")

    if st.button("Görüntüyü Analiz Et"):

        model = load_model(models[selected_model])

        if selected_model == "Generative Model (VAE)":

            img = image.resize((64, 64))
            x = np.array(img, dtype=np.float32) / 255.0
            x = np.expand_dims(x, axis=0)

            prediction = model.predict(x, verbose=0)

            st.image(
                np.clip(prediction[0], 0, 1),
                caption="Yeniden Oluşturulan Görüntü"
            )

        else:

            img = image.resize((128, 128))
            x = np.array(img, dtype=np.float32) / 255.0
            x = np.expand_dims(x, axis=0)

            prediction = model.predict(x, verbose=0)

            index = np.argmax(prediction[0])
            confidence = float(prediction[0][index])

            st.success(
                f"Tahmin: {class_names[index]}"
            )

            st.write(
                f"Model Güven Skoru: %{confidence * 100:.2f}"
            )

st.markdown("---")
st.caption("Hazırlayan: Fatma Kuşçu Koç")
