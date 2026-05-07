# Resultados del modelo v1

## Descripción

Se entrenó un modelo de clasificación binaria para identificar imágenes de hojas de papa como sanas o enfermas.

## Dataset utilizado

Se utilizó un subconjunto balanceado del dataset PlantVillage para hojas de papa.

### Distribución de imágenes

| Conjunto | Sanas | Enfermas | Total |
|---|---:|---:|---:|
| Train | 100 | 100 | 200 |
| Validation | 25 | 25 | 50 |
| Test | 27 | 27 | 54 |

## Modelo utilizado

- Modelo base: MobileNetV2
- Técnica: Transfer learning
- Tamaño de imagen: 224 x 224
- Épocas: 10
- Clasificación: binaria

## Clases

| Valor | Clase |
|---:|---|
| 0 | Enferma |
| 1 | Sana |

## Métricas obtenidas

| Clase | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Enferma | 1.00 | 0.96 | 0.98 | 27 |
| Sana | 0.96 | 1.00 | 0.98 | 27 |

Accuracy general: **0.98**

## Matriz de confusión

| Real / Predicho | Enferma | Sana |
|---|---:|---:|
| Enferma | 26 | 1 |
| Sana | 0 | 27 |

## Interpretación

El modelo clasificó correctamente 53 de 54 imágenes del conjunto de prueba. El único error fue una imagen enferma clasificada como sana.

Este resultado inicial es muy bueno, aunque debe interpretarse con prudencia porque el conjunto de prueba es reducido y proviene del mismo dataset original.

## Limitaciones

- El modelo fue entrenado con pocas imágenes.
- El dataset está balanceado artificialmente.
- El conjunto de prueba tiene solo 54 imágenes.
- El modelo fue entrenado solo con hojas de papa.
- El sistema siempre clasifica como sana o enferma, aunque se cargue una imagen fuera del dominio.
- No identifica el tipo exacto de enfermedad.

## Próximas mejoras

- Probar más imágenes externas al dataset.
- Agregar data augmentation.
- Entrenar una versión v2.
- Agregar explicación visual con Grad-CAM.
- Mejorar la interfaz de Streamlit.