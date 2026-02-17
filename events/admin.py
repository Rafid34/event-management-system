from django.contrib import admin
from .models import Event, Registration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'start_date_time', 'organizer', 'current_attendees', 'max_attendees', 'price')
    list_filter = ('is_online', 'start_date_time')
    search_fields = ('title', 'description', 'location')

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('user', 'event', 'registered_at')
    list_filter = ('registered_at', 'event')
    search_fields = ('user__username', 'event__title')