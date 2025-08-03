from django import forms
from .models import PrivateKey

class AddKeyForm(forms.ModelForm):
    passphrase = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = PrivateKey
        fields = ['label', 'encrypted_value', 'passphrase']
        widgets = {
            'encrypted_value': forms.Textarea(attrs={"rows":3})
        }

class DecryptForm(forms.Form):
    passphrase = forms.CharField(widget=forms.PasswordInput)
