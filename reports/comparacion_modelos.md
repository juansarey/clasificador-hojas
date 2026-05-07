## Resultados modelo v1

| Métrica | Valor |
|---|---:|
| Accuracy | 0.98 |
| Precision enferma | 1.00 |
| Recall enferma | 0.96 |
| F1 enferma | 0.98 |
| Precision sana | 0.96 |
| Recall sana | 1.00 |
| F1 sana | 0.98 |

### Matriz de confusión

| Real / Predicho | Enferma | Sana |
|---|---:|---:|
| Enferma | 26 | 1 |
| Sana | 0 | 27 |

### Interpretación

El modelo v1 clasificó correctamente 53 de 54 imágenes del conjunto de prueba. El único error fue una hoja enferma clasificada como sana. Aunque el desempeño en el test interno fue alto, las pruebas con imágenes externas mostraron dificultades para generalizar, especialmente en hojas sanas tomadas con fondos, encuadres e iluminaciones diferentes.