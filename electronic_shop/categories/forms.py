from django import forms
from categories.models import *

class CategoryForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Name'}))

    class Meta:
        model = Category
        fields = ("__all__")

class SubCategoryForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Name'}))
    category = forms.ModelChoiceField(queryset=Category.objects.all() ,widget=forms.Select(attrs={'class':'form-control'}))

    class Meta:
        model = SubCategory
        fields = ("__all__")
