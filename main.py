from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import pandas as pd
import joblib

app = FastAPI(title="API Bienestar Digital Predictivo")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

try:
    modelo = joblib.load('modelo_uso_celular.pkl')
except Exception as e:
    print(f"Error al cargar el modelo: {e}")

# VALIDACIÓN ESTRICTA DE DATOS (Backend)
class DatosUsuario(BaseModel):
    desbloqueos: int = Field(..., ge=0, le=300, description="Desbloqueos en la última hora")
    hora: int = Field(..., ge=0, le=23, description="Formato 24 horas")
    app_social: int = Field(..., ge=0, le=1)
    duracion_prev: int = Field(..., ge=0, le=60, description="Máximo 60 minutos por hora")
    notificaciones: int = Field(..., ge=0, le=1000, description="Límite de notificaciones")
    dia_semana: int = Field(..., ge=0, le=6)

def calcular_score(desbloqueos, hora, app, duracion, notif):
    score = (desbloqueos * 1.2) + (notif * 0.4) + (duracion * 1.5)
    if hora >= 22 or hora <= 4: score += 15  # Mayor peso al uso nocturno
    if app == 1: score += 15
    return min(round(score), 100)

def generar_perfil(desbloqueos, hora, app, duracion, notif):
    if duracion > 45 and app == 1:
        return "Riesgo Social Crónico"
    elif desbloqueos > 25 and notif > 40:
        return "Alerta de Impulsividad"
    elif (hora >= 22 or hora <= 4) and duracion > 30:
        return "Riesgo de Insomnio Digital"
    else:
        return "Patrón Controlado"

@app.post("/predecir")
def predecir(data: DatosUsuario):
    input_df = pd.DataFrame([{
        "desbloqueos": data.desbloqueos,
        "hora": data.hora,
        "app_social": data.app_social,
        "duracion_prev": data.duracion_prev,
        "notificaciones": data.notificaciones,
        "dia_semana": data.dia_semana
    }])
    
    pred = modelo.predict(input_df)[0]
    prob = modelo.predict_proba(input_df)[0][1]
    
    score = calcular_score(data.desbloqueos, data.hora, data.app_social, data.duracion_prev, data.notificaciones)
    perfil = generar_perfil(data.desbloqueos, data.hora, data.app_social, data.duracion_prev, data.notificaciones)
    
    # Sobreescritura lógica: Si el usuario metió datos muy al límite (ej. 60 min completos en red social)
    if score >= 85 or data.duracion_prev >= 55:
        resultado = "Exposición Crítica"
        prob_final = max(round(prob * 100, 1), 92.0)
    else:
        resultado = "Alerta: Uso Excesivo" if pred == 1 else "Consumo Saludable"
        prob_final = round(prob * 100, 1)

    return {
        "resultado": resultado,
        "probabilidad_porcentaje": prob_final,
        "score_digital": score,
        "perfil_detectado": perfil,
        "analisis_inteligente": f"Tu perfil actual es: {perfil}. Tu nivel de alerta es de {score}/100. El modelo estima un {prob_final}% de probabilidad de que estés desarrollando hábitos perjudiciales en esta franja horaria."
    }