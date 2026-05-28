# DEPENDENCIA-DIGITAL
 Plataforma predictiva impulsada por Machine Learning (Random Forest) y FastAPI que analiza métricas de uso móvil para prevenir la dependencia y fatiga digital mediante diagnósticos conductuales en tiempo real.
# 🧠 Motor Predictivo de Bienestar Digital con IA

Plataforma predictiva impulsada por Machine Learning y FastAPI que analiza métricas de uso móvil para prevenir la dependencia y fatiga digital mediante diagnósticos conductuales en tiempo real.

---

## 1. Problema o necesidad a solucionar
La dependencia a los dispositivos móviles se ha convertido en un problema de salud pública. El diseño de las aplicaciones modernas utiliza esquemas de **refuerzo intermitente** y **scroll infinito** que secuestran los circuitos de dopamina del cerebro, generando distorsión temporal y pérdida de control inhibitorio en los usuarios. 

Este proyecto soluciona la falta de herramientas preventivas al anticipar, mediante Inteligencia Artificial, cuándo una sesión de uso normal está a punto de convertirse en un riesgo de dependencia, permitiendo lanzar intervenciones, alertas y pausas activas antes de que ocurra el comportamiento nocivo.

## 2. Librerías, frameworks y recursos utilizados
**Backend & Machine Learning (Python):**
* `Scikit-Learn`: Construcción, validación y entrenamiento del modelo predictivo.
* `Pandas` y `NumPy`: Manipulación, estructuración y simulación del dataset.
* `Joblib`: Serialización y persistencia del modelo entrenado (`.pkl`).
* `FastAPI` y `Uvicorn`: Creación del servidor y la API RESTful de alto rendimiento.
* `Pydantic`: Validación estricta de las reglas de negocio y los datos de entrada.

**Frontend (Web):**
* `HTML5`, `CSS3` (Variables CSS, Grid, Flexbox) y `JavaScript Vanilla`.
* `Chart.js`: Renderizado dinámico de gráficas estadísticas en canvas.

## 3. Construcción del Dataset y Entradas
El dataset fue construido de forma sintética pero controlada utilizando `numpy.random`, basándose en factores cuantificables de estudios neurológicos reales. Las características (features) seleccionadas fueron:
* Desbloqueos en la última hora.
* Hora del día (rango de 0 a 23, penalizando el uso nocturno).
* Categoría de la app (Redes sociales vs. Productividad).
* Duración de la sesión previa (minutos).
* Volumen de notificaciones recibidas.
* Día de la semana.

**Cantidad de entradas:** Se generaron **200 registros** etiquetados algorítmicamente mediante lógica booleana condicional (Uso Excesivo vs. Uso Normal) para alimentar el entrenamiento.

## 4. Modelos de Machine Learning utilizados
Durante la fase de experimentación (Google Colab) se evaluaron y compararon tres modelos de clasificación:
1. Regresión Logística (*Logistic Regression*)
2. Árbol de Decisión (*Decision Tree*)
3. **Bosque Aleatorio (*Random Forest Classifier*)**

**¿Por qué se eligió Random Forest?**
Se seleccionó como el modelo final debido a su robustez frente al sobreajuste (*overfitting*) al utilizar múltiples árboles de decisión subyacentes. Además, maneja de forma excelente la no linealidad y la correlación entre múltiples variables (por ejemplo, detectar la interacción entre altas horas de la noche y el uso exclusivo de aplicaciones de ocio).

## 5. Nivel de efectividad y métricas
Durante el entrenamiento (con una división de datos `train_test_split` de 80/20), el modelo fue evaluado utilizando métricas de clasificación estándar:
* **Accuracy (Precisión Global):** Capacidad del modelo para predecir correctamente la clase.
* **Classification Report:** Cálculo de *Precision*, *Recall* y *F1-Score* para asegurar que los "falsos positivos" y "falsos negativos" se mantuvieran al mínimo.
* **Matriz de Confusión:** Para visualizar los aciertos reales frente a las equivocaciones de la IA al catalogar la dependencia.

## 6. Predicciones generadas por el sistema
El sistema arroja dos resultados clave simultáneos:
1. **Predicción Binaria (`predict`):** Dictamen determinista que clasifica la sesión como "Uso Excesivo" [1] o "Consumo Saludable" [0].
2. **Predicción Probabilística (`predict_proba`):** Un nivel de certeza porcentual (ej. 85%) sobre el nivel de riesgo, lo que permite medir la intensidad de la adicción en ese instante.

## 7. Integración de las predicciones de cara al usuario
Las predicciones del modelo (clasificación + probabilidad) no se entregan como datos crudos. Se transforman visualmente en una experiencia clínica:
* Generan un **Score de Alerta** numérico.
* Activan alertas visuales dinámicas (Semáforo de colores: Verde para sano, Rojo para crítico).
* Inyectan recomendaciones médicas reales (Ej. Terapia cognitivo-conductual, higiene del sueño) si el algoritmo determina que el usuario cruzó la línea de peligro.

## 8. Arquitectura y explicación del Frontend y Backend
* **Backend (Cerebro Predictivo):** Un microservicio en `FastAPI` que recibe un payload JSON, pasa por la validación dura de `Pydantic` (ej. bloquea si se ingresan más de 60 minutos por hora), convierte los datos en un DataFrame de `Pandas` y consulta el archivo `.pkl` de Scikit-Learn.
* **Frontend (Dashboard Interactivo):** Una *Single Page Application* (SPA) asíncrona. Utiliza `fetch` para comunicarse con la API de Python. Gestiona el DOM en vivo para actualizar gráficas de torta (riesgo vs. seguridad) y de barras (uso real vs. control base) utilizando `Chart.js`, eliminando la necesidad de recargar la página web.

## 9. Aprovechamiento de la predicción para nuevas reglas
Más allá del Machine Learning, se programó lógica condicional (heurística) en el backend que toma los valores predichos y genera un **Perfil Psicológico**. Reglas como:
* Si dura > 45 min en Redes Sociales = "Riesgo Social Crónico".
* Si interactúa entre las 22:00 y las 04:00 = "Riesgo de Insomnio Digital".
Estas reglas se fusionan con la salida matemática de la IA para dar un dictamen altamente personalizado.

## 10. Interfaz Final y Objetivo
La interfaz final es un **Dashboard Operativo** de fondo oscuro (Dark Mode) enfocado en evitar el cansancio visual. 
* **Objetivo:** Educar al usuario sobre sus propios hábitos mediante comparativas visuales, generar un diagnóstico preventivo en segundos y proveer un historial local de sesiones y consejos científicos. Fue diseñado para ser claro, contundente y fácil de leer para cualquier persona, sin importar su conocimiento técnico.

---
**Desarrollado por:** Diego Alejandro Antolinez
*Estudiante de Ingeniería de Sistemas.*
