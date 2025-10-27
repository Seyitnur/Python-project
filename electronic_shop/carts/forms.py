from django import forms
from carts.models import *

class OrderForm(forms.ModelForm):

    payment = [
        ('Cash','By Cash'),   
        ('Card','By Card'),   
    ]

    customer_name = forms.CharField(widget=forms.TextInput(attrs={'class':'checkout_input', 'placeholder':'Full Name'}))
    customer_phone = forms.CharField(widget=forms.TextInput(attrs={'class':'checkout_input', 'placeholder':'Phone(+993)'}))
    customer_address = forms.CharField(widget=forms.TextInput(attrs={'class':'checkout_input', 'placeholder':'Address'}))
    customer_description = forms.CharField(required=False ,widget=forms.TextInput(attrs={'class':'checkout_input', 'placeholder':'Description (not necessary)'}))
    payment_type = forms.CharField(widget=forms.Select(attrs={'class':'checkout_input'}, choices=payment))

    class Meta:
        model = Order
        exclude = ['cart', 'created_at', 'updated_at','status']

class OrderStatusForm(forms.ModelForm):

    statuses = [
        ('Ordered','Ordered'),
        ('Preparing','Preparing'),
        ('Sent','Sent'),
        ('Delivered','Delivered'),
    ]

    status = forms.CharField(label="", widget=forms.Select(choices=statuses, attrs={'class':'form-select'}))

    class Meta:
        model = Order
        fields = ['status']