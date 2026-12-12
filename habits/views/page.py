from datetime import timedelta

from django.conf import settings
from django.http import FileResponse
from django.shortcuts import render
from django.utils import timezone

from habits.models import Habit
from habits.services import (
    filter_visible_habits,
    get_countdown_progress,
    get_habit_stats,
    get_quota_progress,
    pick_habit_phrase,
)


def index_page(request):
    habits = []
    if request.user.is_authenticated:
        now = timezone.localtime()
        today = now.date()
        yesterday = today - timedelta(days=1)
        impulse_unlocked = bool(request.session.get('impulse_unlocked', False))
        queryset = (
            filter_visible_habits(
                Habit.objects.filter(user=request.user, is_active=True),
                impulse_unlocked,
            )
            .prefetch_related('logs')
            .order_by('scheduled_start', 'chain_position', 'id')
        )
        habits = list(queryset)
        for habit in habits:
            logs = list(habit.logs.all())
            habit.is_done_today = any(
                log.event_date == today and log.is_completed for log in logs
            )
            yesterday_logs = [log for log in logs if log.event_date == yesterday]
            last_marker = yesterday_logs[0].marker if yesterday_logs else ''
            missed_yesterday = not any(log.is_completed for log in yesterday_logs)
            stats = get_habit_stats(habit)
            habit.phrase = pick_habit_phrase(
                habit,
                streak=stats['streak'],
                last_marker=last_marker,
                missed_yesterday=missed_yesterday,
            )
            habit.quota_progress = get_quota_progress(habit, now, logs=logs)
            habit.countdown_progress = get_countdown_progress(
                habit,
                today,
                completed_count=stats['completed'],
            )
    return render(request, 'habits/index.html', {'habits': habits})


def archive_page(request):
    habits = []
    if request.user.is_authenticated:
        impulse_unlocked = bool(request.session.get('impulse_unlocked', False))
        habits = list(
            filter_visible_habits(
                Habit.objects.filter(user=request.user, is_active=False),
                impulse_unlocked,
            ).order_by('title', 'id')
        )
    return render(request, 'habits/archive.html', {'habits': habits})


def service_worker(request):
    sw_path = settings.BASE_DIR / 'static' / 'service-worker.js'
    return FileResponse(open(sw_path, 'rb'), content_type='application/javascript')
