from rest_framework import serializers
from .models import Horario, Cita, Alerta
from .models import Horario, Cita, Alerta, DocumentoSeguimiento

class HorarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Horario
        fields = '__all__'

class CitaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cita
        fields = '__all__'

class AlertaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alerta
        fields = '__all__'

class DocumentoSeguimientoSerializer(serializers.ModelSerializer):
    archivo_url = serializers.SerializerMethodField()

    class Meta:
        model = DocumentoSeguimiento
        fields = [
            "id",
            "estudiante",
            "docente_nombre",
            "titulo",
            "google_docs_url",
            "archivo",
            "archivo_url",
            "creado_en",
        ]

    def get_archivo_url(self, obj):
        if not obj.archivo:
            return ""
        request = self.context.get("request")
        return request.build_absolute_uri(obj.archivo.url) if request else obj.archivo.url