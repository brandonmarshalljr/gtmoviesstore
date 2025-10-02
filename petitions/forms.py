from django import forms
from .models import Petition

class PetitionForm(forms.ModelForm):
    name = forms.CharField(
        required=True,
        label="Name of the movie you'd like to see here!",
        widget=forms.Textarea(attrs={
            'rows': 1, 
            'class': 'form-control',
        })
    )
    description = forms.CharField(
        required=True,
        label="Give a short description of the movie here.",
        widget=forms.Textarea(attrs={
            'rows': 2, 
            'class': 'form-control',
        })
    )
    class Meta:
        model = Petition
        fields = ['name','description']