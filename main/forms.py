from django import forms

from .models import Book, Category


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        # fields = '__all__'
        # fields = ['name', 'text', 'price', 'image', 'category', 'published']
        exclude = ['views']
        widgets = {
            'name': forms.TextInput(attrs={
                # 'style': 'width: 500px; padding: 10px; border-radius: 10px;'
                'class': 'form-control'
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                # 'placeholder': 'Matni'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
            'published': forms.CheckboxInput(attrs={
                'class': 'checkbox-inline'
            })
        }
