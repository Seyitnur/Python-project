from django import forms
from profiles.models import *

class ProfileForm(forms.ModelForm):

    genders = [
        ('Male','Male'),
        ('Female','Female'),
    ]

    full_name = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Full Name'}))
    phone = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Phone'}))
    address = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Address'}))
    gender = forms.CharField(widget=forms.RadioSelect(choices=genders, attrs={'style':'height: 15px; width: 30px; display: inline-block;'}))
    dob = forms.DateField(widget=forms.DateInput(attrs={'class':'form-control', 'type':'date'})) 

    class Meta:
        model = Profile
        fields = '__all__'
        exclude = ['user']