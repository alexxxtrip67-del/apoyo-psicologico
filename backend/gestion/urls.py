from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    HorarioViewSet,
    CitaViewSet,
    AlertaViewSet,
    DocumentoSeguimientoViewSet,
    chat_psicologico,
)

router = DefaultRouter()
router.register(r"horarios", HorarioViewSet, basename="horarios")
router.register(r"citas", CitaViewSet, basename="citas")
router.register(r"alertas", AlertaViewSet, basename="alertas")
router.register(
    r"documentos-seguimiento",
    DocumentoSeguimientoViewSet,
    basename="documentos-seguimiento",
)

urlpatterns = [
    path("", include(router.urls)),
    path("chat-psicologico/", chat_psicologico, name="chat-psicologico"),
]