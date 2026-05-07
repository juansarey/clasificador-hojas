# Clasificador de hojas sanas y enfermas

Proyecto de práctica de visión por computadora para clasificar imágenes de hojas de papa como **sanas** o **enfermas** utilizando aprendizaje profundo.

## Objetivo

Desarrollar un prototipo simple que permita cargar una imagen de una hoja y obtener una clasificación preliminar:

- Sana
- Enferma

El proyecto fue realizado como práctica para comprender el flujo completo de un sistema de IA aplicado a imágenes.

## Tecnologías utilizadas

- Python
- TensorFlow / Keras
- MobileNetV2
- scikit-learn
- Matplotlib
- Pillow
- Streamlit

## Dataset

Se utilizó un subconjunto del dataset PlantVillage correspondiente a hojas de papa.

Clases originales utilizadas:

- `Potato___healthy`
- `Potato___Early_blight`
- `Potato___Late_blight`

Para este proyecto se agruparon en dos clases:

| Clase original | Clase final |
|---|---|
| Potato___healthy | sana |
| Potato___Early_blight | enferma |
| Potato___Late_blight | enferma |

El dataset no se incluye en este repositorio. Debe descargarse por separado y ubicarse en:

```text
dataset/original/

Estructura del proyecto
app/
  app.py

src/
  preparar_dataset.py
  explorar_dataset.py
  entrenar_modelo.py
  entrenar_modelo_v2.py
  evaluar_modelo.py
  evaluar_modelo_v2.py
  predecir_imagen.py

docs/
  documento_inicial.md

reports/
  resultados y pruebas del modelo
Instalación

Crear entorno virtual:

python -m venv .venv

Activar entorno virtual en Windows:

.venv\Scripts\activate

Instalar dependencias:

pip install -r requirements.txt
Preparar dataset

Una vez descargado el dataset, ejecutar:

python src/preparar_dataset.py

Esto genera la estructura:

dataset/train/
dataset/validation/
dataset/test/
Entrenar modelo

Modelo v1:

python src/entrenar_modelo.py

Modelo v2 con data augmentation:

python src/entrenar_modelo_v2.py
Evaluar modelo
python src/evaluar_modelo.py

o:

python src/evaluar_modelo_v2.py
Ejecutar aplicación
streamlit run app/app.py
Resultados del modelo v1

El modelo v1 obtuvo los siguientes resultados sobre el conjunto interno de prueba:

Métrica	Valor
Accuracy	0.98
Precision enferma	1.00
Recall enferma	0.96
F1 enferma	0.98
Precision sana	0.96
Recall sana	1.00
F1 sana	0.98

Matriz de confusión:

[[26, 1],
 [ 0, 27]]
Limitaciones
El dataset utilizado es reducido.
El modelo fue entrenado solo con hojas de papa.
El sistema no identifica la enfermedad específica.
El resultado es educativo y no constituye diagnóstico agronómico profesional.
El modelo puede fallar con imágenes externas que tengan fondos, encuadres o iluminaciones diferentes al dataset original.
Próximas mejoras
Agregar más imágenes externas.
Mejorar generalización.
Agregar Grad-CAM.
Registrar pruebas en CSV.
Permitir comparación entre modelos desde la interfaz.