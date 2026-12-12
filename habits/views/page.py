from django.shortcuts import render

from habits.models import Habit


def index_page(request):
    habits = Habit.objects.none()
    if request.user.is_authenticated:
        habits = Habit.objects.filter(user=request.user, is_active=True).order_by(
            'scheduled_start',
            'chain_position',
            'id',
        )
    return render(request, 'habits/index.html', {'habits': habits})
