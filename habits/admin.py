from django.contrib import admin

from .models import Habit, HabitLog


@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'mode', 'scheduled_start', 'is_core', 'is_active')
    list_filter = ('mode', 'is_core', 'is_active')
    search_fields = ('title',)


@admin.register(HabitLog)
class HabitLogAdmin(admin.ModelAdmin):
    list_display = ('habit', 'event_date', 'marker', 'is_completed')
    list_filter = ('marker', 'is_completed')
