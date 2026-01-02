from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Rating, Price
class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=False)
    class Meta:
        model = User; fields = ('username','email','password1','password2')
class LoginForm(forms.Form):
    username = forms.CharField(); password = forms.CharField(widget=forms.PasswordInput)
class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating; fields = ('score','comment')
class PriceForm(forms.ModelForm):
    class Meta:
        model = Price; fields = ('key','price')
