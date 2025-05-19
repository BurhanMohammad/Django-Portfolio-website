from django import forms
from .models import Contact

class ContactCreationForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = (
            'name','email','subject','message'
        )
        widgets = {
            'name': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Enter Name'}),
            'email': forms.EmailInput(attrs={'class':'form-control', 'placeholder':'Enter Email'}),
            'subject': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Enter Subject'}),
            'message': forms.Textarea(attrs={'class':'form-control', 'placeholder':'Enter Message'})
        }