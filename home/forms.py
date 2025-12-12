from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
              'name': forms.TextInput(attrs={'class': 'input'}),
              'email': forms.EmailInput(attrs={'class': 'input'}),
              'subject': forms.TextInput(attrs={'class': 'input'}),
              'message': forms.Textarea(attrs={'class': 'textarea'}),
        }


