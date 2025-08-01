from django import forms

class TodoItemForm(forms.Form):
    message = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control'}))