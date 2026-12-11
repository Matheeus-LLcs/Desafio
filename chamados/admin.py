from django.contrib import admin
from .models import Usuario
from .models import Chamado

admin.site.register(Usuario)
admin.site.register(Chamado)