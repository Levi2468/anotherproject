from django import forms
from .models import ModelBase


class StudentsForm(forms.ModelForm):
    class Meta:
        model=ModelBase
        fields='__all__'
#CRUD - Create ,Read ,update and delete