from django import forms
from .models import ProfileUser, Comments


class ProfileUserForm(forms.ModelForm):
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if ProfileUser.objects.filter(email=email).exists():
            raise forms.ValidationError('this email alreade exist')
        return email

    class Meta:
        model = ProfileUser
        fields = ['username', 'first_name', 'last_name', 'email', 'age', 'password', ]
        widgets = {
            'first_name' : forms.TextInput(attrs={'class': "form-control"}),
            'username': forms.TextInput(attrs={'class': "form-control"}),
            'last_name': forms.TextInput(attrs={'class': "form-control"}),
            'email': forms.TextInput(attrs={'class': "form-control"}),
            'age': forms.TextInput(attrs={'class': "form-control"}),
            'password': forms.PasswordInput(attrs={'class': "form-control"})
        }


class ProfileLoginForm(forms.Form):
    username = forms.CharField(label='username')
    password = forms.CharField(widget=forms.PasswordInput, label='password')


class CommentInlineForm(forms.ModelForm):
    class Meta:
        model = Comments
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            for field in self.fields:
                self.fields[field].disabled = True
