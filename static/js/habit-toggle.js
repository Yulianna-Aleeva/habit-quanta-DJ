import { getCookie } from './cookies.js';

async function handleToggle(button) {
  const card = button.closest('[data-habit-id]');
  if (!card) {
    return;
  }
  const habitId = card.dataset.habitId;
  const response = await fetch(`/api/habits/${habitId}/toggle/`, {
    method: 'POST',
    headers: {
      'X-CSRFToken': getCookie('csrftoken'),
    },
  });
  const data = await response.json();
  if (!response.ok) {
    if (data.detail) {
      button.title = data.detail;
      button.textContent = data.detail;
    }
    return;
  }
  const done = Boolean(data.is_completed);
  card.classList.toggle('habit-card--done', done);
  button.setAttribute('aria-pressed', String(done));
  button.title = '';
  button.textContent = done ? 'Сделано' : 'Отметить';
}

export function initHabitToggles() {
  document.addEventListener('click', (event) => {
    const button = event.target.closest('.habit-card__toggle');
    if (button) {
      handleToggle(button);
    }
  });
}
