from django.db.models import Q, QuerySet

from habits.models import Habit, HabitMode, ImpulsePrivacy


def filter_visible_habits(queryset: QuerySet[Habit], impulse_unlocked: bool) -> QuerySet[Habit]:
    if impulse_unlocked:
        return queryset
    return queryset.exclude(
        Q(mode=HabitMode.IMPULSE) & Q(impulse_privacy=ImpulsePrivacy.PIN_LOCKED)
    )
