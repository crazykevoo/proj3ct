from django.contrib import admin
from .models import Event, Comment, Profile

class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_by', 'date', 'approved')
    list_filter = ('approved', 'date')
    actions = ['approve_events']

    def approve_events(self, request, queryset):
        queryset.update(approved=True)
    approve_events.short_description = "Mark selected events as approved"

admin.site.register(Event, EventAdmin)
admin.site.register(Comment)
admin.site.register(Profile)