from django import forms
from message.models import *

class MessageForm(forms.ModelForm):
    full_name = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Full Name'}))
    subject = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Subject'}))
    message = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Message...'}))

    class Meta:
        model = Message
        fields = ("__all__")
