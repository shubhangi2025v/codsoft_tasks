from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):

    BUS_CHOICES = [
        ("Solapur Express", "Solapur Express - ₹300"),
        ("Hyderabad Express", "Hyderabad Express - ₹500"),
        ("Mumbai Express", "Mumbai Express - ₹450"),
        ("Pune Express", "Pune Express - ₹350"),
    ]

    bus = forms.ChoiceField(
        choices=BUS_CHOICES,
        widget=forms.Select(attrs={
            "class": "form-control"
        })
    )

    class Meta:
        model = Booking

        fields = [
            'name',
            'email',
            'phone',
            'bus',
            'travel_date',
            'seats'
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter Name'
            }),

            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter Email'
            }),

            'phone': forms.TextInput(attrs={
                'placeholder': 'Enter Phone'
            }),

            'travel_date': forms.DateInput(attrs={
                'type': 'date'
            }),

            'seats': forms.NumberInput(attrs={
                'placeholder': 'Number of Seats',
                'min':1
            }),
        }