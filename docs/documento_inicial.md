# Clasificador de hojas sanas y enfermas mediante visión por computadora

## Descripción

Este proyecto consiste en desarrollar un prototipo capaz de recibir una imagen de una hoja vegetal y clasificarla como sana o enferma mediante técnicas de visión por computadora y aprendizaje profundo.

## Objetivo general

Desarrollar un prototipo que permita clasificar imágenes de hojas como sanas o enfermas utilizando un dataset público y una interfaz simple de prueba.

## Alcance inicial

Incluye:

- Uso de imágenes de hojas.
- Clasificación binaria: sana o enferma.
- Entrenamiento de un modelo de clasificación.
- Evaluación con métricas básicas.
- Interfaz simple para cargar una imagen y mostrar el resultado.

No incluye:

- Diagnóstico agronómico profesional.
- Identificación exacta de cada enfermedad.
- Aplicación móvil.
- Uso en producción real.
- Recomendaciones de tratamiento.

## Pruebas manuales de la app

| Imagen | Clase real | Clase predicha | Confianza | Correcto |
|---|---|---|---:|---|
| sana_test_0000.jpg | sana | sana | 98% | Sí |
| enferma_test_0000.jpg | enferma | enferma | 91% | Sí |