from django.contrib import admin
from .models import Pen

@admin.register(Pen)
class PenAdmin(admin.ModelAdmin):
    list_display = ('brand', 'name', 'color', 'pen_type', 'views_count')  # добавили views_count
    list_filter = ('brand', 'color', 'pen_type')
    search_fields = ('name', 'brand', 'description')
    list_editable = ()
    ordering = ('brand', 'name')
    readonly_fields = ('views_count',)  # сделаем поле только для чтения
    fieldsets = (
        ('Основная информация', {
            'fields': ('brand', 'name', 'description')
        }),
        ('Технические характеристики', {
            'fields': ('color', 'pen_type')
        }),
        ('Статистика', {
            'fields': ('views_count',),
            'classes': ('collapse',)
        }),
        ('Изображение', {
            'fields': ('image',),
            'classes': ('collapse',)
        }),
    )