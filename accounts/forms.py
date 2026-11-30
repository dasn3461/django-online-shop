from django import forms
from .models import Account, UserProfile


class RegistrationForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Enter Password',
                'class': 'form-control',
            }
        )
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Confirm Password',
                'class': 'form-control',
            }
        )
    )

    class Meta:
        model = Account

        fields = [
            'first_name',
            'last_name',
            'phone_number',
            'email',
            'password',
        ]

        widgets = {
            'first_name': forms.TextInput(
                attrs={
                    'placeholder': 'Enter First Name',
                    'class': 'form-control',
                }
            ),

            'last_name': forms.TextInput(
                attrs={
                    'placeholder': 'Enter Last Name',
                    'class': 'form-control',
                }
            ),

            'phone_number': forms.TextInput(
                attrs={
                    'placeholder': 'Enter Phone Number',
                    'class': 'form-control',
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'placeholder': 'Enter Email Address',
                    'class': 'form-control',
                }
            ),
        }

    def clean(self):

        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password != confirm_password:
            raise forms.ValidationError(
                'Password does not match!'
            )

        return cleaned_data
        
        
        
        
class UserForm(forms.ModelForm):
    class Meta:
        model = Account
        fields = ('first_name', 'last_name', 'phone_number')

        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
            }),
        }


class UserProfileForm(forms.ModelForm):
    profile_picture = forms.ImageField(
        required=False,
        error_messages={
            'invalid': "Image file only"
        },
        widget=forms.FileInput(attrs={
            'class': 'form-control',
        })
    )
    class Meta:
        model = UserProfile
        fields = ('address_line_1', 'address_line_2', 'profile_picture', 'city', 'division', 'country')

        widgets = {
            'address_line_1': forms.TextInput(attrs={
                'class': 'form-control',
            }),
            'address_line_2': forms.TextInput(attrs={
                'class': 'form-control',
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control',
            }),
            'division': forms.TextInput(attrs={
                'class': 'form-control',
            }),
            'country': forms.TextInput(attrs={
                'class': 'form-control',
            }),
        }
        