from django.contrib import admin

# Register your models here.

from django.contrib import admin

from .models import Nacionalidad, Autor, Comuna, Direccion, Biblioteca, Lector, TipoCategoria, Categoria, Libro, Prestamo

admin.site.register(Nacionalidad)
admin.site.register(Autor)
admin.site.register(Comuna)
admin.site.register(Direccion)
admin.site.register(Biblioteca)
admin.site.register(Lector)
admin.site.register(TipoCategoria)
admin.site.register(Categoria)
admin.site.register(Libro)
admin.site.register(Prestamo)
