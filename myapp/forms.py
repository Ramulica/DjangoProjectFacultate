from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser
from datetime import date


class RegisterForm(UserCreationForm):
    phone = forms.CharField(required=True)
    birthday = forms.DateField(required=True, widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = CustomUser
        fields = [
            "username", "email", "password1", "password2",
            "phone", "drinker_type", "birthday", "gender", "relation_to_owner"
        ]

    # VALIDĂRI

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        if not phone.isdigit():
            raise forms.ValidationError("Telefonul trebuie să conțină doar cifre.")
        return phone

    def clean_birthday(self):
        birthday = self.cleaned_data["birthday"]
        if birthday > date.today():
            raise forms.ValidationError("Data nașterii nu poate fi în viitor.")
        return birthday

    def clean_relation_to_owner(self):
        relation = self.cleaned_data["relation_to_owner"]
        if relation == "":
            raise forms.ValidationError("Selectează o relație.")
        return relation


class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
    remember_me = forms.BooleanField(required=False)