from django import forms

class OrderForm(forms.Form):
    customer_name = forms.CharField()
    email = forms.EmailField()