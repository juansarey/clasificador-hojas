from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import tensorflow as tf
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"
MODELS_DIR = BASE_DIR / "models"
REPORTS_DIR = BASE_DIR / "reports"

IMG_SIZE = (224, 224)
BATCH_SIZE = 16

TEST_DIR = DATASET_DIR / "test"
MODEL_PATH = MODELS_DIR / "modelo_hojas_v2.keras"

print("Cargando modelo...")
model = tf.keras.models.load_model(MODEL_PATH)

print("Cargando dataset de prueba...")
test_ds = tf.keras.utils.image_dataset_from_directory(
    TEST_DIR,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="binary",
    shuffle=False,
)

class_names = test_ds.class_names
print("Clases detectadas:", class_names)

y_true = []
y_pred = []

print("Realizando predicciones...")

for images, labels in test_ds:
    predictions = model.predict(images, verbose=0)
    predicted_classes = (predictions >= 0.5).astype(int).flatten()

    y_true.extend(labels.numpy().astype(int).flatten())
    y_pred.extend(predicted_classes)

print("\nReporte de clasificación:")
print(classification_report(y_true, y_pred, target_names=class_names))

cm = confusion_matrix(y_true, y_pred)

print("Matriz de confusión:")
print(cm)

disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=class_names)
disp.plot(values_format="d")
plt.title("Matriz de confusión - Modelo hojas v2")
plt.savefig(REPORTS_DIR / "matriz_confusion_v2.png")
plt.show()

print(f"Matriz de confusión guardada en: {REPORTS_DIR / 'matriz_confusion_v2.png'}")