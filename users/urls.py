from django.urls import path

from .views import update_pin_view, verify_pin_view

urlpatterns = [
    path('pins/set/', update_pin_view, name='pin-set'),
    path('pins/verify/', verify_pin_view, name='pin-verify'),
]
