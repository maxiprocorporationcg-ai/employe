
from django import forms
from django.forms import widgets
from .models import Employe

class EmployeForm(forms.ModelForm):
    class Meta:  # <--- Doit être indenté ici (4 espaces)
        model = Employe
        fields = ['nom', 'email' , 'poste', 'salaire']
        widgets = {
            'nom' : forms.TextInput(attrs = {
                'class' : 'input w-full',
                'placeholder' : 'Nom'
            }),
               'email' : forms.TextInput(attrs = {
                'class' : 'input w-full',
                'placeholder' : 'Email'
            }),
               'poste' : forms.TextInput(attrs = {
                'class' : 'input w-full',
                'placeholder' : 'Poste'
            }),
               'salaire' : forms.TextInput(attrs = {
                'class' : 'input w-full',
                'placeholder' : 'Salaire'
            })
        }