from django import forms

class ReviewForm(forms.Form):
    user_name = forms.CharField(label="username", max_length=100)    