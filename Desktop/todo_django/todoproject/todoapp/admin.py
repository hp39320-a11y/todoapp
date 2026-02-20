from django.contrib import admin
from .models import Index
# Register your models here.
@admin.register(Index)
class contactAdmin(admin.ModelAdmin):
    list_display=('name',)
    readonly_fields=('created_at',
                     )