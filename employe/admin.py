from django.contrib import admin
from .models import *
# Register your models here.
class AdminEmploye(admin.ModelAdmin):
    list_display = ('id','nom','email','poste','salaire')

admin.site.register(Employe, AdminEmploye)