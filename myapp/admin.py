from django.contrib import admin
from .models import Player

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'date_joined', 'position', 'salary_payment', 'currency', 'contact_person')
    search_fields = ('=id', 'name', 'position', 'contact_person')