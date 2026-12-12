const HABITS_KEY = 'habit_quanta_habits_v1';
const LOGS_KEY = 'habit_quanta_logs_v1';

export function getTodayIso() {
  const now = new Date();
  const year = now.getFullYear();
  const month = String(now.getMonth() + 1).padStart(2, '0');
  const day = String(now.getDate()).padStart(2, '0');
  return `${year}-${month}-${day}`;
}

export function loadHabits() {
  const raw = localStorage.getItem(HABITS_KEY);
  return raw ? JSON.parse(raw) : [];
}

export function saveHabits(habits) {
  localStorage.setItem(HABITS_KEY, JSON.stringify(habits));
}

export function loadLogs() {
  const raw = localStorage.getItem(LOGS_KEY);
  return raw ? JSON.parse(raw) : [];
}

export function saveLogs(logs) {
  localStorage.setItem(LOGS_KEY, JSON.stringify(logs));
}

export function addHabit(title, scheduledStart) {
  const habits = loadHabits();
  const nextId = habits.reduce((max, item) => Math.max(max, item.id), 0) + 1;
  const habit = {
    id: nextId,
    title: title.trim(),
    scheduledStart: scheduledStart || null,
    isActive: true,
  };
  habits.push(habit);
  saveHabits(habits);
  return habit;
}

export function updateHabit(habitId, patch) {
  const habits = loadHabits().map((item) =>
    item.id === habitId ? { ...item, ...patch } : item
  );
  saveHabits(habits);
}

export function deleteHabitForever(habitId) {
  saveHabits(loadHabits().filter((item) => item.id !== habitId));
  saveLogs(loadLogs().filter((log) => log.habitId !== habitId));
}

export function isHabitDoneToday(habitId) {
  const today = getTodayIso();
  return loadLogs().some(
    (log) => log.habitId === habitId && log.eventDate === today && log.isCompleted
  );
}

export function toggleHabitToday(habitId) {
  const today = getTodayIso();
  const logs = loadLogs();
  const existing = logs.find(
    (log) => log.habitId === habitId && log.eventDate === today
  );
  if (existing) {
    existing.isCompleted = !existing.isCompleted;
  } else {
    logs.push({ habitId, eventDate: today, isCompleted: true });
  }
  saveLogs(logs);
}
