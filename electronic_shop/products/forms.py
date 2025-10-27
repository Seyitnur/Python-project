from django import forms
from products.models import *
from categories.models import *

class ProductForm(forms.ModelForm):

    stock = [
        ('True','In Stock'),   
        ('False','Not In Stock'),   
    ]

    name = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Name'}))
    subcategory = forms.ModelChoiceField(queryset=SubCategory.objects.all().order_by('name') ,widget=forms.Select(attrs={'class':'form-control'}))
    description = forms.CharField(widget=forms.Textarea(attrs={'class':'form-control', 'placeholder':'Description...'}))
    old_price = forms.DecimalField(required=False ,widget=forms.NumberInput(attrs={'class':'form-control', 'placeholder':'Old Price(not necessary)'}))
    new_price = forms.DecimalField(widget=forms.NumberInput(attrs={'class':'form-control', 'placeholder':'New Price'}))
    in_stock = forms.BooleanField(widget=forms.Select(attrs={'class':'form-control'}, choices=stock))

    class Meta:
        model = Product
        fields = ("__all__")
