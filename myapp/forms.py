import re

from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import Player

class PlayerForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = ['name', 'date_joined', 'position', 'salary_payment', 'currency', 'contact_person']
        widgets = {
            'date_joined': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_date_joined(self):
        date_joined = self.cleaned_data['date_joined']
        today = timezone.localdate()
        
        # we check that the joining date is not in the future
        if date_joined > today:
            raise ValidationError("You can only add dates from the past or today.")
        #here, we check that the joining date is not before 1980, because we decided that the club was established in 1980
        if date_joined < timezone.datetime(1980, 1, 1).date():
            raise ValidationError("You can only add dates from 1980 onwards, because players couldn't join the club before it was established in 1980")

        return date_joined

    def clean_salary_payment(self):
        salary_payment = self.cleaned_data['salary_payment']

        #now, making sure that the salaries are all positive or 0 (we decided that they could be 0)
        if salary_payment < 0:
            raise ValidationError('Salary must be 0 or greater than 0.')

        return salary_payment
        
        
        # here too, making sure that the names are only names and do not contain any special characters or numbers
    def clean_name(self):
        name = self.cleaned_data['name'].strip()

        if not re.fullmatch(r'[A-Za-z ]+', name):
            raise ValidationError('Name must contain letters only (no numbers or special characters).')
        
        if len(name) == 1:
            raise ValidationError('Name is too short.')
        
        return name
        # here too, making sure that the names are only names and do not contain any special characters or numbers
    def clean_contact_person(self):
        contact_person = self.cleaned_data['contact_person'].strip()

        if len(contact_person) == 1:
            raise ValidationError('Contact person name is too short.')

        if not re.fullmatch(r'[A-Za-z ]+', contact_person):
            raise ValidationError('Contact person must contain letters only (no numbers or special characters).')

        return contact_person
    
    