from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "modelo_hojas_v1.keras"

IMG_SIZE = (224, 224)

# Cambiá esta ruta por la imagen que quieras probar
IMAGE_PATH = BASE_DIR / "dataset" / "test" / "sana" / "sana_test_0000.jpg"

print("Cargando modelo...")
model = tf.keras.models.load_model(MODEL_PATH)

print(f"Cargando imagen: {IMAGE_PATH}")
image = Image.open(IMAGE_PATH).convert("RGB")
image = image.resize(IMG_SIZE)

image_array = np.array(image)
image_array = np.expand_dims(image_array, axis=0)

prediction = model.predict(image_array, verbose=0)[0][0]

# Según TensorFlow, las clases quedaron en orden alfabético:
# 0 = enferma
# 1 = sana
if prediction >= 0.5:
    clase = "sana"
    confianza = prediction
else:
    clase = "enferma"
    confianza = 1 - prediction

print("\nResultado de la predicción")
print("-------------------------")
print(f"Clase predicha: {clase}")
print(f"Confianza: {confianza:.2%}")
print(f"Valor bruto del modelo: {prediction:.4f}")