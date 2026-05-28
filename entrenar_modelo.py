import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib # Librería para guardar el modelo

# 1. Generar los datos (tu código original)
np.random.seed(42)
data = pd.DataFrame({
    "desbloqueos": np.random.randint(1, 30, 200),
    "hora": np.random.randint(0, 24, 200),
    "app_social": np.random.randint(0, 2, 200),
    "duracion_prev": np.random.randint(1, 60, 200),
    "notificaciones": np.random.randint(0, 50, 200),
    "dia_semana": np.random.randint(0, 7, 200),
})

data["uso_excesivo"] = (
    (data["desbloqueos"] > 10) & 
    (data["hora"] > 18) & 
    (data["app_social"] == 1)
).astype(int)

X = data.drop("uso_excesivo", axis=1)
y = data["uso_excesivo"]

# 2. Entrenar el modelo
modelo = RandomForestClassifier()
modelo.fit(X, y)

# 3. Guardar el modelo en un archivo
joblib.dump(modelo, 'modelo_uso_celular.pkl')
print("✅ Modelo entrenado y guardado como 'modelo_uso_celular.pkl'")