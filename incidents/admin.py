from django.contrib import admin
from .models import Incident


@admin.register(Incident)
class IncidentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'description',
        'status',
        'source',
        'created_at',
    )
    list_filter = (
        'status',
        'source',
    )
    search_fields = (
        'description',
    )
