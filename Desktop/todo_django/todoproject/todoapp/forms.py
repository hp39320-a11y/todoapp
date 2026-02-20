from django import forms
from .models import Index
class indexs(forms.ModelForm):
    class Meta:
        model=Index
        fields=['name',]