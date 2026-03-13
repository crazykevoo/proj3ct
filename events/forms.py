from django import forms
from .models import Event, Comment
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'date', 'photo']

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['body']

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = ['profile_picture']

class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100, 
        widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Your Name'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class':'form-control', 'placeholder':'Your Email'})
    )
    subject = forms.CharField(
        max_length=150, 
        widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Subject'})
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={'class':'form-control', 'placeholder':'Your Message', 'rows':5})
    )