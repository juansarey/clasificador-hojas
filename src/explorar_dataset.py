from pathlib import Path
import matplotlib.pyplot as plt
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"

SPLITS = ["train", "validation", "test"]
CLASES = ["sana", "enferma"]


def contar_imagenes():
    print("Cantidad de imágenes por carpeta:\n")

    for split in SPLITS:
        print(f"{split.upper()}:")
        for clase in CLASES:
            carpeta = DATASET_DIR / split / clase
            imagenes = list(carpeta.glob("*"))
            print(f"  {clase}: {len(imagenes)} imágenes")
        print()


def mostrar_ejemplos():
    fig, axes = plt.subplots(2, 4, figsize=(10, 5))

    for fila, clase in enumerate(CLASES):
        carpeta = DATASET_DIR / "train" / clase
        imagenes = list(carpeta.glob("*"))[:4]

        for columna, ruta_img in enumerate(imagenes):
            img = Image.open(ruta_img)
            axes[fila, columna].imshow(img)
            axes[fila, columna].set_title(clase)
            axes[fila, columna].axis("off")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    contar_imagenes()
    mostrar_ejemplos()