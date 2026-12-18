
from django import forms
from .models import Recipe


class RecipeForm(forms.ModelForm):

    class Meta:
        model = Recipe

        fields = [
            'name',
            'category',
            'description',
            'ingredients',
            'instructions',
            'cooking_time'
        ]

        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 3
            }),
            'ingredients': forms.Textarea(attrs={
                'rows': 4
            }),
            'instructions': forms.Textarea(attrs={
                'rows': 5
            }),
        }
