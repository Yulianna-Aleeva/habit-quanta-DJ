from rest_framework import serializers

from habits.models import HabitLog


class HabitLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = HabitLog
        fields = [
            'id',
            'uid',
            'habit',
            'event_date',
            'actual_start',
            'actual_end',
            'actual_duration_seconds',
            'completed_quantity',
            'marker',
            'edit_scope',
            'is_completed',
            'completed_at',
            'note',
        ]
        read_only_fields = ['id', 'uid', 'completed_at']
