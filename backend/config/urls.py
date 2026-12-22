from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from gestion.views import (
    HorarioViewSet,
    CitaViewSet,
    AlertaViewSet,
    DocumentoSeguimientoViewSet,
    chat_psicologico,
)

router = DefaultRouter()
router.register(r'horarios', HorarioViewSet)
router.register(r'citas', CitaViewSet)
router.register(r'alertas', AlertaViewSet)
router.register(r'documentos-seguimiento', DocumentoSeguimientoViewSet, basename='documentos-seguimiento')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/chat/', chat_psicologico, name='chat_psicologico'),
]