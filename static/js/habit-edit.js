import { getCookie } from './cookies.js';

async function handleEdit(button) {
  const card = button.closest('[data-habit-id]');
  if (!card) {
    return;
  }
  const titleNode = card.querySelector('.habit-card__title');
  const timeNode = card.querySelector('.habit-card__time');
  const currentTitle = titleNode ? titleNode.textContent.trim() : '';
  const currentTime = timeNode ? timeNode.textContent.trim() : '';

  const nextTitle = window.prompt('Новое название привычки:', currentTitle);
  if (nextTitle === null) {
    return;
  }
  const trimmedTitle = nextTitle.trim();
  if (!trimmedTitle) {
    return;
  }
  const nextTime = window.prompt('Время начала (ЧЧ:ММ или пусто):', currentTime);
  if (nextTime === null) {
    return;
  }
  const payload = {
    title: trimmedTitle,
    scheduled_start: nextTime.trim() || null,
  };
  const habitId = card.dataset.habitId;
  const response = await fetch(`/api/habits/${habitId}/`, {
    method: 'PATCH',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': getCookie('csrftoken'),
    },
    body: JSON.stringify(payload),
  });
  if (response.ok) {
    window.location.reload();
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
