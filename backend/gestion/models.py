from django.db import models

class Horario(models.Model):
    fecha = models.CharField(max_length=50)
    hora = models.CharField(max_length=50)
    modalidad = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.fecha} - {self.hora} ({self.modalidad})"

class Cita(models.Model):
    estudiante = models.CharField(max_length=100)
    fecha = models.CharField(max_length=50)
    hora = models.CharField(max_length=50)
    modalidad = models.CharField(max_length=50)
    estado = models.CharField(max_length=50, default='En espera')
    nota_psicologa = models.TextField(blank=True, default="")
    
    def __str__(self):
        return f"{self.estudiante} - {self.fecha} ({self.estado})"

class Alerta(models.Model):
    estudiante = models.CharField(max_length=100)
    motivo = models.TextField()
    fecha = models.CharField(max_length=50)

    def __str__(self):
        return f"Alerta: {self.estudiante}"

class DocumentoSeguimiento(models.Model):
    estudiante = models.CharField(max_length=120)
    docente_nombre = models.CharField(max_length=120)
    titulo = models.CharField(max_length=180)
    google_docs_url = models.URLField(blank=True, default="")
    archivo = models.FileField(upload_to="seguimiento_docs/", blank=True, null=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado_en"]