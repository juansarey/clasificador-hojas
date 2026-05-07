from PIL import Image

# Más adelante vamos a cambiar esta ruta por una imagen real del dataset.
# Ruta de la imagen a abrir.
ruta_imagen = "dataset/ejemplo.jpg"

# Carga la imagen desde el disco.
imagen = Image.open(ruta_imagen)

# Muestra metadatos básicos de la imagen.
print("Formato:", imagen.format)
print("Tamaño:", imagen.size)
print("Modo:", imagen.mode)

# Abre una vista previa de la imagen.
imagen.show()