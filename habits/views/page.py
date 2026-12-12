from django.shortcuts import render
from django.utils import timezone

from habits.models import Habit, HabitLog
from habits.services import filter_visible_habits


def index_page(request):
    habits = []
    if request.user.is_authenticated:
        today = timezone.localdate()
        impulse_unlocked = bool(request.session.get('impulse_unlocked', False))
        queryset = filter_visible_habits(
            Habit.objects.filter(user=request.user, is_active=True),
            impulse_unlocked,
        ).order_by('scheduled_start', 'chain_position', 'id')
        habits = list(queryset)
        done_ids = set(
            HabitLog.objects.filter(
                habit__in=habits,
                event_date=today,
                is_completed=True,
            ).values_list('habit_id', flat=True)
        )
        for habit in habits:
            habit.is_done_today = habit.id in done_ids
    return render(request, 'habits/index.html', {'habits': habits})
