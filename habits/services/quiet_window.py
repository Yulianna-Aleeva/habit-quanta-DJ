from datetime import datetime, time, timedelta


def is_in_quiet_window(value: time, quiet_start: time, quiet_end: time) -> bool:
    if quiet_start <= quiet_end:
        return quiet_start <= value < quiet_end
    return value >= quiet_start or value < quiet_end


def shift_out_of_quiet_window(
    dt: datetime,
    quiet_start: time | None,
    quiet_end: time | None,
) -> datetime:
    if not quiet_start or not quiet_end:
        return dt
    current_time = dt.time()
    if not is_in_quiet_window(current_time, quiet_start, quiet_end):
        return dt
    target_date = dt.date()
    if quiet_start > quiet_end and current_time >= quiet_start:
        target_date += timedelta(days=1)
    return datetime.combine(target_date, quiet_end, tzinfo=dt.tzinfo)
