from django.contrib import admin

from .models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('email', 'avatar_preset', 'calendar_layout', 'is_staff', 'is_active')
    list_filter = ('calendar_layout', 'is_staff', 'is_active')
    search_fields = ('email',)
