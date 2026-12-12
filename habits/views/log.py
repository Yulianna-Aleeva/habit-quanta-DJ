from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from habits.models import HabitLog
from habits.serializers import HabitLogSerializer


class HabitLogViewSet(viewsets.ModelViewSet):
    serializer_class = HabitLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return HabitLog.objects.filter(habit__user=self.request.user).select_related('habit')
