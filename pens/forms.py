from django import forms
from .models import Pen

class PenForm(forms.ModelForm):
    class Meta:
        model = Pen
        fields = ['brand', 'name', 'description', 'pen_type', 'color', 'image']  # views_count не включаем
        widgets = {
            'brand': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Например: Parker, Pilot, Lamy'
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Название модели'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Опишите особенности ручки...',
                'rows': 4
            }),
            'pen_type': forms.Select(attrs={
                'class': 'form-select'
            }),
            'color': forms.Select(attrs={
                'class': 'form-select'
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }
        labels = {
            'brand': 'Производитель/Бренд',
            'name': 'Название модели',
            'description': 'Описание',
            'pen_type': 'Тип ручки',
            'color': 'Цвет чернил',
            'image': 'Изображение',
        }