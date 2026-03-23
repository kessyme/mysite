from django.contrib import admin
from .models import Libro


@admin.register(Libro)

class LibroAdmin(admin.ModelAdmin):
    list_display = ['titolo', 'autore', 'anno', 'genere']
    list_filter = ['autore', 'anno', 'genere']
    search_fields = ['titolo', 'autore', 'genere']
