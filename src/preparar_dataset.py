from pathlib import Path
import random
import shutil

# Semilla para que la división sea repetible
random.seed(42)

# Rutas principales
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"
ORIGINAL_DIR = DATASET_DIR / "original"

# Carpetas originales del dataset
HEALTHY_DIR = ORIGINAL_DIR / "Potato___healthy"
EARLY_BLIGHT_DIR = ORIGINAL_DIR / "Potato___Early_blight"
LATE_BLIGHT_DIR = ORIGINAL_DIR / "Potato___Late_blight"

# Carpetas finales
TRAIN_DIR = DATASET_DIR / "train"
VALIDATION_DIR = DATASET_DIR / "validation"
TEST_DIR = DATASET_DIR / "test"

# Cantidades a usar
TRAIN_COUNT = 100
VALIDATION_COUNT = 25
TEST_COUNT = 27

TOTAL_PER_CLASS = TRAIN_COUNT + VALIDATION_COUNT + TEST_COUNT


def crear_carpetas_finales():
    """Crea las carpetas train, validation y test para sana/enferma."""
    for split_dir in [TRAIN_DIR, VALIDATION_DIR, TEST_DIR]:
        for clase in ["sana", "enferma"]:
            carpeta = split_dir / clase
            carpeta.mkdir(parents=True, exist_ok=True)


def listar_imagenes(carpeta):
    """Devuelve todas las imágenes de una carpeta."""
    extensiones = ["*.jpg", "*.jpeg", "*.png", "*.JPG", "*.JPEG", "*.PNG"]
    imagenes = []
    for extension in extensiones:
        imagenes.extend(carpeta.glob(extension))
    return imagenes


def limpiar_dataset_generado():
    """Borra train, validation y test si ya existían, para regenerarlos."""
    for split_dir in [TRAIN_DIR, VALIDATION_DIR, TEST_DIR]:
        if split_dir.exists():
            shutil.rmtree(split_dir)


def copiar_imagenes(imagenes, clase):
    """Copia imágenes a train, validation y test usando nombres únicos."""
    train_imgs = imagenes[:TRAIN_COUNT]
    validation_imgs = imagenes[TRAIN_COUNT:TRAIN_COUNT + VALIDATION_COUNT]
    test_imgs = imagenes[TRAIN_COUNT + VALIDATION_COUNT:TOTAL_PER_CLASS]

    for i, img in enumerate(train_imgs):
        nuevo_nombre = f"{clase}_train_{i:04d}{img.suffix.lower()}"
        shutil.copy2(img, TRAIN_DIR / clase / nuevo_nombre)

    for i, img in enumerate(validation_imgs):
        nuevo_nombre = f"{clase}_validation_{i:04d}{img.suffix.lower()}"
        shutil.copy2(img, VALIDATION_DIR / clase / nuevo_nombre)

    for i, img in enumerate(test_imgs):
        nuevo_nombre = f"{clase}_test_{i:04d}{img.suffix.lower()}"
        shutil.copy2(img, TEST_DIR / clase / nuevo_nombre)


def main():
    print("Preparando dataset...")

    # Validar que existan las carpetas originales
    for carpeta in [HEALTHY_DIR, EARLY_BLIGHT_DIR, LATE_BLIGHT_DIR]:
        if not carpeta.exists():
            raise FileNotFoundError(f"No se encontró la carpeta: {carpeta}")

    limpiar_dataset_generado()
    crear_carpetas_finales()

    # Imágenes sanas
    imagenes_sanas = listar_imagenes(HEALTHY_DIR)
    random.shuffle(imagenes_sanas)

    if len(imagenes_sanas) < TOTAL_PER_CLASS:
        raise ValueError(
            f"No hay suficientes imágenes sanas. "
            f"Se necesitan {TOTAL_PER_CLASS} y hay {len(imagenes_sanas)}."
        )

    imagenes_sanas = imagenes_sanas[:TOTAL_PER_CLASS]

    # Imágenes enfermas: combinamos Early blight + Late blight
    imagenes_enfermas = listar_imagenes(EARLY_BLIGHT_DIR) + listar_imagenes(LATE_BLIGHT_DIR)
    random.shuffle(imagenes_enfermas)

    if len(imagenes_enfermas) < TOTAL_PER_CLASS:
        raise ValueError(
            f"No hay suficientes imágenes enfermas. "
            f"Se necesitan {TOTAL_PER_CLASS} y hay {len(imagenes_enfermas)}."
        )

    imagenes_enfermas = imagenes_enfermas[:TOTAL_PER_CLASS]

    copiar_imagenes(imagenes_sanas, "sana")
    copiar_imagenes(imagenes_enfermas, "enferma")

    print("Dataset preparado correctamente.")
    print(f"Train: {TRAIN_COUNT} sanas y {TRAIN_COUNT} enfermas")
    print(f"Validation: {VALIDATION_COUNT} sanas y {VALIDATION_COUNT} enfermas")
    print(f"Test: {TEST_COUNT} sanas y {TEST_COUNT} enfermas")


if __name__ == "__main__":
    main()