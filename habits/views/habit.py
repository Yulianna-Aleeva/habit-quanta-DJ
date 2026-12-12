from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from habits.models import Habit
from habits.serializers import HabitSerializer
from habits.services import export_habit_data, import_logs_into_habit, toggle_habit_today


class HabitViewSet(viewsets.ModelViewSet):
    serializer_class = HabitSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Habit.objects.filter(user=self.request.user)
            .select_related('parent_habit')
            .prefetch_related('logs')
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'], url_path='toggle')
    def toggle_today(self, request, pk=None):
        habit = self.get_object()
        return Response(toggle_habit_today(habit))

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
