import {
  addHabit,
  isHabitDoneToday,
  loadHabits,
  toggleHabitToday,
  updateHabit,
} from './storage.js';

function createEditForm(habit, onDone) {
  const form = document.createElement('form');
  form.className = 'habit-edit';
  form.autocomplete = 'off';

  const titleInput = document.createElement('input');
  titleInput.type = 'text';
  titleInput.required = true;
  titleInput.value = habit.title;
  titleInput.setAttribute('aria-label', 'Новое название привычки');

  const timeInput = document.createElement('input');
  timeInput.type = 'time';
  timeInput.value = habit.scheduledStart || '';
  timeInput.setAttribute('aria-label', 'Время начала');

  const saveButton = document.createElement('button');
  saveButton.type = 'submit';
  saveButton.textContent = 'Сохранить';

  const cancelButton = document.createElement('button');
  cancelButton.type = 'button';
  cancelButton.className = 'habit-edit__cancel';
  cancelButton.textContent = 'Отмена';

  cancelButton.addEventListener('click', () => form.remove());
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const trimmed = titleInput.value.trim();
    if (!trimmed) {
      return;
    }
    updateHabit(habit.id, {
      title: trimmed,
      scheduledStart: timeInput.value || null,
    });
    onDone();
  });

  form.append(titleInput, timeInput, saveButton, cancelButton);
  return form;
}

function renderHabits() {
  const container = document.getElementById('habits-list');
  container.textContent = '';
  const habits = loadHabits().filter((item) => item.isActive);
  if (!habits.length) {
    const empty = document.createElement('p');
    empty.textContent = 'Привычек пока нет.';
    container.append(empty);
    return;
  }

  for (const habit of habits) {
    const done = isHabitDoneToday(habit.id);
    const card = document.createElement('article');
    card.className = done ? 'habit-card habit-card--done' : 'habit-card';

    const info = document.createElement('div');
    const title = document.createElement('p');
    title.className = 'habit-card__title';
    title.textContent = habit.title;
    info.append(title);

    if (habit.scheduledStart) {
      const time = document.createElement('p');
      time.className = 'habit-card__time';
      time.textContent = habit.scheduledStart;
      info.append(time);
    }

    const actions = document.createElement('div');
    actions.className = 'habit-card__actions';

    const toggleButton = document.createElement('button');
    toggleButton.type = 'button';
    toggleButton.textContent = done ? 'Сделано' : 'Отметить';
    toggleButton.addEventListener('click', () => {
      toggleHabitToday(habit.id);
      renderHabits();
    });

    const editButton = document.createElement('button');
    editButton.type = 'button';
    editButton.textContent = 'Изменить';
    editButton.addEventListener('click', () => {
      const existing = card.querySelector('.habit-edit');
      if (existing) {
        existing.remove();
        return;
      }
      card.append(createEditForm(habit, renderHabits));
    });

    const archiveButton = document.createElement('button');
    archiveButton.type = 'button';
    archiveButton.className = 'habit-card__delete';
    archiveButton.textContent = 'Убрать';
    archiveButton.addEventListener('click', () => {
      if (!window.confirm(`Убрать «${habit.title}» в архив?`)) {
        return;
      }
      updateHabit(habit.id, { isActive: false });
      renderHabits();
    });

    actions.append(toggleButton, editButton, archiveButton);
    card.append(info, actions);
    container.append(card);
  }
}

document.getElementById('habit-create-form').addEventListener('submit', (event) => {
  event.preventDefault();
  const form = event.currentTarget;
  const title = form.elements.title.value.trim();
  const scheduledStart = form.elements.scheduled_start.value;
  if (!title) {
    return;
  }
  addHabit(title, scheduledStart);
  form.reset();
  renderHabits();
});

renderHabits();
