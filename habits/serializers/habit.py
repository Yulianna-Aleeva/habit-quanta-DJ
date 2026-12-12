from django.utils import timezone
from rest_framework import serializers

from habits.models import Habit
from habits.services import get_countdown_progress, get_habit_stats, get_quota_progress


class HabitSerializer(serializers.ModelSerializer):
    stats = serializers.SerializerMethodField()
    quota_progress = serializers.SerializerMethodField()
    countdown_progress = serializers.SerializerMethodField()

    class Meta:
        model = Habit
        fields = [
            'id',
            'uid',
            'parent_habit',
            'title',
            'description',
            'place',
            'icon',
            'mode',
            'impulse_privacy',
            'reactor_kind',
            'chain_order_mode',
            'chain_position',
            'execution_type',
            'target_quantity',
            'quantity_unit',
            'duration_seconds',
            'countdown_target_count',
            'countdown_target_date',
            'schedule_type',
            'weekdays',
            'scheduled_start',
            'scheduled_end',
            'repeat_interval',
            'repeat_unit',
            'quota_count',
            'quota_period',
            'active_days',
            'rest_days',
            'cycle_start_date',
            'quiet_start',
            'quiet_end',
            'is_core',
            'fluctuation_enabled',
            'reward_title',
            'reward_image',
            'is_active',
            'created_at',
            'stats',
            'quota_progress',
            'countdown_progress',
        ]
        read_only_fields = [
            'id',
            'uid',
            'created_at',
            'stats',
            'quota_progress',
            'countdown_progress',
        ]

    def get_stats(self, obj: Habit) -> dict:
        return get_habit_stats(obj)

    def get_quota_progress(self, obj: Habit) -> dict | None:
        return get_quota_progress(obj, timezone.localtime())

    def get_countdown_progress(self, obj: Habit) -> dict | None:
        stats = get_habit_stats(obj)
        return get_countdown_progress(
            obj,
            timezone.localdate(),
            completed_count=stats['completed'],
        )
