# Pruebas externas del modelo v1

## Descripción

Se probaron imágenes externas no pertenecientes al dataset original PlantVillage. El objetivo fue evaluar la capacidad de generalización del modelo frente a imágenes con condiciones diferentes de fondo, iluminación, resolución y encuadre.

| Imagen | Clase real | Clase predicha | Confianza | Correcto | Observación |
|---|---|---|---:|---|---|
| enferma1.jpeg | enferma | enferma | 99.76% | Sí | Lesión visible, hoja afectada claramente |
| enferma2.jpeg | enferma | enferma | 88.82% | Sí | Imagen más oscura, lesión visible |
| enferma3.jpeg | enferma | enferma | 85.12% | Sí | Manchas múltiples visibles |
| enferma4.jpeg | enferma | enferma | 99.63% | Sí | Necrosis visible |
| enferma5.jpeg | enferma | enferma | 97.38% | Sí | Varias hojas con zonas afectadas |
| sana1.jpeg | sana | enferma | 91.07% | No | Planta completa, fondo con tierra, no coincide con formato del dataset |
| sana2.jpeg | sana | enferma | 69.08% | No | Fondo blanco, imagen distinta al dataset, confianza más baja |
| sana3.jpeg | sana | sana | 63.50% | Sí | Varias hojas aisladas, confianza baja |
| sana4.jpeg | sana | enferma | 98.16% | No | Muchas hojas juntas, iluminación y textura diferentes |
| sana5.jpeg | sana | enferma | 99.63% | No | Planta completa, baja calidad, fondo complejo |