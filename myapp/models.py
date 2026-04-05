from django.db import models

class Player(models.Model):
    POSITION_CHOICES = [
        ('Setter', 'Setter'),
        ('Outside Hitter', 'Outside Hitter'),
        ('Opposite', 'Opposite'),
        ('Middle Blocker', 'Middle Blocker'),
        ('Libero', 'Libero'),
        ('Defensive Specialist', 'Defensive Specialist'),
    ]

    CURRENCY_CHOICES = [
        ('USD', 'USD'),
        ('EUR', 'EUR'),
        ('LBP', 'LBP'),
    ]

    name = models.CharField(max_length=100)
    date_joined = models.DateField()
    position = models.CharField(max_length=30, choices=POSITION_CHOICES)
    salary_payment = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default='USD')
    contact_person = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.id} - {self.name}"