from django.contrib import admin
from .models import Horario, Cita, Alerta

admin.site.register(Horario)
admin.site.register(Cita)
admin.site.register(Alerta)