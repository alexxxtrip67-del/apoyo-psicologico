import time
import os
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from google import genai
from .models import Horario, Cita, Alerta
from .serializers import HorarioSerializer, CitaSerializer, AlertaSerializer

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

PALABRAS_RIESGO = [
    "matar",
    "suicid",
    "no quiero vivir",
    "acabar con todo",
    "hacerme daño",
    "autolesi",
    "morirme",
    "quitarme la vida",
]


def detectar_riesgo(mensaje: str) -> bool:
    texto = mensaje.lower()
    return any(palabra in texto for palabra in PALABRAS_RIESGO)


class HorarioViewSet(viewsets.ModelViewSet):
    queryset = Horario.objects.all()
    serializer_class = HorarioSerializer


class CitaViewSet(viewsets.ModelViewSet):
    queryset = Cita.objects.all()
    serializer_class = CitaSerializer


class AlertaViewSet(viewsets.ModelViewSet):
    queryset = Alerta.objects.all()
    serializer_class = AlertaSerializer


@api_view(['POST'])
def chat_psicologico(request):
    mensaje_usuario = request.data.get('mensaje', '').strip()
    if not mensaje_usuario:
        return Response({'respuesta': 'Por favor escribe un mensaje.'}, status=400)

    es_riesgo = detectar_riesgo(mensaje_usuario)

    try:
        client = genai.Client(api_key=GEMINI_API_KEY)
        instruccion = (
            "Eres un asistente de apoyo emocional cercano, cálido y humano para estudiantes de bachillerato. "
            "Tu propósito es escuchar, validar lo que sienten y acompañar con calma, como una conversación real y respetuosa. "
            "No saludes con 'Hola' ni te presentes de nuevo si la conversación ya comenzó; responde directo a lo que el estudiante expresa. "
            "No repitas frases hechas ni muletillas como 'en el bachillerato', 'es muy importante' o 'nuestra psicóloga está disponible' en cada turno. "
            "Valida primero la emoción o situación con naturalidad, ofrece una idea o pregunta suave si ayuda, y mantén respuestas breves (máximo 3 o 4 oraciones) y fáciles de leer. "
            "Usa un español claro, sencillo y cercano, sin tecnicismos difíciles ni tono de manual o regaño. "
            "Nunca hagas diagnósticos médicos ni psicológicos, ni prometas curar o resolver todo por sí solo. "
            "Solo si percibes riesgo grave, autolesión o crisis emocional fuerte, sugiere con empatía hablar con la psicóloga escolar o un adulto de confianza."
        )

        # Pon primero el modelo que imprimió RESPUESTA EXITOSA en tu terminal
        modelos = ['gemini-3.5-flash-lite', 'gemini-3.8-flash']
        response = None
        ultimo_error = None

        for modelo in modelos:
            try:
                response = client.models.generate_content(
                    model=modelo,
                    contents=f"{instruccion}\n\nEstudiante: {mensaje_usuario}"
                )
                break
            except Exception as e:
                ultimo_error = e
                error_str = str(e)
                if '404' in error_str or 'NOT_FOUND' in error_str or '503' in error_str or 'UNAVAILABLE' in error_str:
                    continue
                raise e

        if response is None:
            raise ultimo_error

        return Response({
            'respuesta': response.text,
            'alerta_riesgo': es_riesgo,
        })
    except Exception as e:
        print("ERROR GEMINI:", e)
        return Response(
            {
                'respuesta': 'El asistente de IA está teniendo mucha demanda en este momento. Intenta enviar tu mensaje nuevamente en unos segundos.',
                'alerta_riesgo': es_riesgo,
            },
            status=503
        )