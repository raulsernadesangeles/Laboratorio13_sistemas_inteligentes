# Laboratorio13_sistemas_inteligentes

Análisis del modelo MLP

El modelo Perceptrón Multicapa obtuvo un Accuracy de 0.7364, equivalente al 73.64 % de predicciones correctas sobre el conjunto de prueba. Este resultado demuestra que la red neuronal logró identificar patrones en los datos de los clientes para realizar predicciones sobre el abandono del servicio.

El conjunto de datos presentó 5174 clientes que permanecieron en la empresa y 1869 que abandonaron el servicio. Esta diferencia entre las clases debe considerarse al interpretar el Accuracy, ya que esta métrica por sí sola no permite conocer completamente el rendimiento del modelo en cada categoría.

En conclusión, el modelo consiguió un rendimiento inicial de 73.64 %, aunque podría mejorarse mediante ajustes en su arquitectura y parámetros de entrenamiento.


Preguntas de análisis – Laboratorio MLP

1. ¿Qué diferencia existe entre un perceptrón simple y un multicapa?
El perceptrón simple tiene una sola capa de salida, mientras que el multicapa posee capas ocultas que permiten aprender patrones más complejos.

2. ¿Qué función cumplen las capas ocultas?
Permiten identificar características y relaciones complejas entre los datos para mejorar las predicciones.

3. ¿Por qué se utiliza ReLU?
Porque introduce no linealidad, facilita el aprendizaje y permite entrenar redes neuronales de manera eficiente.

4. ¿Qué ocurre si aumentamos el número de neuronas?
El modelo puede aprender patrones más complejos, pero también aumenta el costo de entrenamiento y el riesgo de sobreajuste.

5. ¿Qué es el overfitting?
Es cuando el modelo aprende demasiado los datos de entrenamiento y tiene dificultades para predecir correctamente datos nuevos.

6. ¿Por qué se utiliza stratify=y?
Porque mantiene aproximadamente la misma proporción de clases (Yes y No) en los conjuntos de entrenamiento y prueba.