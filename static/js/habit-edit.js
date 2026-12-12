import { getCookie } from './cookies.js';

function createEditForm(card, currentTitle, currentTime) {
  const form = document.createElement('form');
  form.className = 'habit-edit';
  form.autocomplete = 'off';

  const titleInput = document.createElement('input');
  titleInput.type = 'text';
  titleInput.name = 'title';
  titleInput.required = true;
  titleInput.value = currentTitle;
  titleInput.setAttribute('aria-label', 'Новое название привычки');

  const timeInput = document.createElement('input');
  timeInput.type = 'time';
  timeInput.name = 'scheduled_start';
  timeInput.value = currentTime;
  timeInput.setAttribute('aria-label', 'Время начала');

  const saveButton = document.createElement('button');
  saveButton.type = 'submit';
  saveButton.textContent = 'Сохранить';

  const cancelButton = document.createElement('button');
  cancelButton.type = 'button';
  cancelButton.className = 'habit-edit__cancel';
  cancelButton.textContent = 'Отмена';

  form.append(titleInput, timeInput, saveButton, cancelButton);

  cancelButton.addEventListener('click', () => {
    form.remove();
  });

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    const trimmedTitle = titleInput.value.trim();
    if (!trimmedTitle) {
      return;
    }
    const habitId = card.dataset.habitId;
    const response = await fetch(`/api/habits/${habitId}/`, {
      method: 'PATCH',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': getCookie('csrftoken'),
      },
      body: JSON.stringify({
        title: trimmedTitle,
        scheduled_start: timeInput.value || null,
      }),
    });
    if (response.ok) {
      window.location.reload();
    }
  });

  return form;
}

function handleEdit(button) {
  const card = button.closest('[data-habit-id]');
  if (!card) {
    return;
  }
  const existingForm = card.querySelector('.habit-edit');
  if (existingForm) {
    existingForm.remove();
    return;
  }
  const titleNode = card.querySelector('.habit-card__title');
  const timeNode = card.querySelector('.habit-card__time');
  const currentTitle = titleNode ? titleNode.textContent.trim() : '';
  const currentTime = timeNode ? timeNode.textContent.trim() : '';

  const form = createEditForm(card, currentTitle, currentTime);
  card.append(form);
  const titleInput = form.querySelector('input[name=\'title\']');
  if (titleInput) {
    titleInput.focus();
  }
}

export function initHabitEdits() {
  document.addEventListener('click', (event) => {
    const button = event.target.closest('.habit-card__edit');
    if (button) {
      handleEdit(button);
    }
  });
}
