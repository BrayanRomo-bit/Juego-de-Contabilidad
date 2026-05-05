# models.py
# niveles/models.py
from django.db import models

class Nivel(models.Model):
    # Definimos las opciones de mecánicas que tendrá tu juego
    OPCIONES_MECANICA = [
        ('trivia', 'Trivia de Velocidad'),
        ('cuenta_t', 'Arrastrar: Cuenta T (Cargo y Abono)'),
        ('balance', 'Rompecabezas: Balance General'),
        ('cascada', 'Ordenar: Estado de Resultados'),
        ('conexion', 'Conexión Final'),
    ]

    numero = models.IntegerField(unique=True) 
    titulo = models.CharField(max_length=100)
    texto_introduccion = models.TextField()
    
    # ¡NUEVO CAMPO! Le decimos al nivel qué motor de juego usar
    tipo_mecanica = models.CharField(
        max_length=20, 
        choices=OPCIONES_MECANICA, 
        default='trivia'
    )

    def __str__(self):
        return f"Nivel {self.numero}: {self.titulo}"

class Pregunta(models.Model):
    nivel = models.ForeignKey(Nivel, on_delete=models.CASCADE, related_name='preguntas')
    concepto = models.CharField(max_length=255)
    respuesta_correcta = models.CharField(max_length=100)
    
    # NUEVO CAMPO: Para guardar el valor en dinero de la cuenta (Ej. 5000)
    monto = models.IntegerField(default=0, blank=True, null=True)
    orden = models.IntegerField(default=0, blank=True, null=True)
    opcion_falsa_1 = models.CharField(max_length=100, blank=True, null=True)
    opcion_falsa_2 = models.CharField(max_length=100, blank=True, null=True)
    opcion_falsa_3 = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.concepto