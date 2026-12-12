from datetime import date

from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from habits.models import EditScope, Habit
from habits.serializers import HabitSerializer
from habits.services import (
    delete_habit_event,
    export_habit_data,
    filter_visible_habits,
    import_logs_into_habit,
    toggle_habit_today,
    update_habit_event,
)


class HabitViewSet(viewsets.ModelViewSet):
    serializer_class = HabitSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = (
            Habit.objects.filter(user=self.request.user)
            .select_related('parent_habit')
            .prefetch_related('logs')
        )
        impulse_unlocked = bool(self.request.session.get('impulse_unlocked', False))
        return filter_visible_habits(queryset, impulse_unlocked)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'], url_path='toggle')
    def toggle_today(self, request, pk=None):
        habit = self.get_object()
        try:
            result = toggle_habit_today(habit)
        except ValueError as exc:
            return Response({'detail': str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(result)

    @action(detail=True, methods=['patch', 'delete'], url_path='event')
    def manage_event(self, request, pk=None):
        habit = self.get_object()
        scope = request.data.get('scope', EditScope.ONLY_THIS)
        if scope not in EditScope.values:
            return Response({'detail': 'Неверная область изменения.'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            event_date = date.fromisoformat(request.data['event_date'])
        except (KeyError, TypeError, ValueError):
            return Response({'detail': 'Укажи event_date в формате YYYY-MM-DD.'}, status=status.HTTP_400_BAD_REQUEST)

        if request.method == 'DELETE':
            return Response(delete_habit_event(habit, event_date, scope))

        result = update_habit_event(
            habit,
            event_date,
            scope,
            log_updates=request.data.get('log_updates'),
            habit_updates=request.data.get('habit_updates'),
        )
        return Response(result)

    @action(detail=True, methods=['get'], url_path='export')
    def export_archive(self, request, pk=None):
        habit = self.get_object()
        return Response(export_habit_data(habit))

    @action(detail=True, methods=['post'], url_path='import-logs')
    def import_logs(self, request, pk=None):
        habit = self.get_object()
        try:
            imported = import_logs_into_habit(habit, request.data)
        except (KeyError, TypeError, ValueError) as exc:
            return Response({'detail': str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response({'imported': imported})
