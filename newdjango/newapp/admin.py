from django.contrib import admin
from .models import ModelBase

class StudentAdmin(admin.ModelAdmin):
    list_display=('email','name','age','id','location')
    search_fields = ('name', 'id')
    list_filter = ('location',)
    ordering = ('name',)

admin.site.register(ModelBase,StudentAdmin)

