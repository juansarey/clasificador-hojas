# Pruebas externas del modelo v2

## Descripción

Se evaluó el modelo v2, entrenado con data augmentation, sobre imágenes externas no pertenecientes al dataset original. El objetivo fue observar si la incorporación de aumentación de datos mejoraba la generalización frente a imágenes con fondos, encuadres e iluminaciones diferentes.

| Imagen | Clase real | Clase predicha v1 | Clase predicha v2 | Confianza v2 | ¿Mejoró? | Observación |
|---|---|---|---|---:|---|---|
| sana1.jpeg | sana | enferma | enferma | 92.19% | No | Planta completa con fondo de tierra |
| sana2.jpeg | sana | enferma | enferma | 62.29% | Parcial | Sigue mal, pero baja la confianza |
| sana3.jpeg | sana | sana | sana | 86.62% | Sí | Mejoró claramente la confianza |
| sana4.jpeg | sana | enferma | enferma | 93.67% | No | Muchas hojas juntas y fondo natural |
| sana5.jpeg | sana | enferma | enferma | 99.54% | No | Baja calidad, planta completa y fondo complejo |

## Conclusión

El modelo v2 mostró una mejora parcial respecto del modelo v1, especialmente en una imagen sana que aumentó su confianza de clasificación correcta. Sin embargo, continúa fallando en imágenes externas con condiciones diferentes a las del dataset original. Esto sugiere que la data augmentation aplicada no es suficiente para resolver el problema de generalización. Para mejorar el desempeño, será necesario incorporar imágenes externas reales al conjunto de entrenamiento, especialmente imágenes sanas con fondos naturales, plantas completas y distintas condiciones de iluminación.