from django import forms
from sliders.models import *
from products.models import *
from categories.models import *

class SliderForm(forms.ModelForm):
    title = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Title'}))
    description = forms.CharField(widget=forms.Textarea(attrs={'class':'form-control', 'placeholder':'Description...'}))
    product = forms.ModelChoiceField(queryset=Product.objects.all().order_by('name'), widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Slider
        fields = ("__all__")

class CollectionForm(forms.ModelForm):
    title = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Title'}))
    text = forms.CharField(widget=forms.Textarea(attrs={'class':'form-control', 'placeholder':'Text...'}))
    category = forms.ModelChoiceField(queryset=Category.objects.all().order_by('name'), widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = Collection
        fields = ("__all__")