from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import HorarioViewSet, CitaViewSet, AlertaViewSet, chat_psicologico

router = DefaultRouter()
router.register(r'horarios', HorarioViewSet)
router.register(r'citas', CitaViewSet)
router.register(r'alertas', AlertaViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('chat/', chat_psicologico, name='chat_psicologico'),
]