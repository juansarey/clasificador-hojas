from pathlib import Path

import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image

# Rutas del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent
#MODEL_PATH = BASE_DIR / "models" / "modelo_hojas_v1.keras"
MODEL_PATH = BASE_DIR / "models" / "modelo_hojas_v2.keras"

IMG_SIZE = (224, 224)


@st.cache_resource
def cargar_modelo():
    """Carga el modelo una sola vez para que la app sea más rápida."""
    return tf.keras.models.load_model(MODEL_PATH)


def preparar_imagen(imagen):
    """Convierte la imagen al formato que necesita el modelo."""
    imagen = imagen.convert("RGB")
    imagen = imagen.resize(IMG_SIZE)

    arreglo = np.array(imagen)
    arreglo = np.expand_dims(arreglo, axis=0)

    return arreglo


def clasificar_imagen(modelo, imagen):
    """Devuelve clase predicha, confianza y valor bruto del modelo."""
    imagen_preparada = preparar_imagen(imagen)

    prediccion = modelo.predict(imagen_preparada, verbose=0)[0][0]

    # El modelo quedó con este criterio:
    # valor cercano a 0 = enferma
    # valor cercano a 1 = sana
    if prediccion >= 0.5:
        clase = "sana"
        confianza = prediccion
    else:
        clase = "enferma"
        confianza = 1 - prediccion

    return clase, confianza, prediccion


st.set_page_config(
    page_title="Clasificador de hojas",
    page_icon="🍃",
    layout="centered",
)

st.title("Clasificador de hojas sanas y enfermas")
st.write(
    "Subí una imagen de una hoja de papa y el sistema intentará clasificarla "
    "como **sana** o **enferma**."
)

st.info(
    "Este prototipo es solo educativo. No representa un diagnóstico agronómico profesional."
)

modelo = cargar_modelo()

archivo = st.file_uploader(
    "Seleccioná una imagen",
    type=["jpg", "jpeg", "png"],
)

if archivo is not None:
    imagen = Image.open(archivo)

    st.subheader("Imagen cargada")
    st.image(imagen, use_container_width=True)

    if st.button("Analizar imagen"):
        clase, confianza, valor_bruto = clasificar_imagen(modelo, imagen)

        st.subheader("Resultado")

        if clase == "sana":
            st.success(f"Clase predicha: {clase.upper()}")
        else:
            st.error(f"Clase predicha: {clase.upper()}")

        st.write(f"**Confianza:** {confianza:.2%}")
        st.write(f"**Valor bruto del modelo:** {valor_bruto:.4f}")

        st.caption(
            "Interpretación del valor bruto: cercano a 0 indica 'enferma'; "
            "cercano a 1 indica 'sana'."
        )
else:
    st.write("Esperando que cargues una imagen...")