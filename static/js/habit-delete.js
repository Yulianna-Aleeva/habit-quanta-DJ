import { getCookie } from './cookies.js';

function getTodayIso() {
  const now = new Date();
  const year = now.getFullYear();
  const month = String(now.getMonth() + 1).padStart(2, '0');
  const day = String(now.getDate()).padStart(2, '0');
  return `${year}-${month}-${day}`;
}

async function handleDelete(button) {
  const card = button.closest('[data-habit-id]');
  if (!card) {
    return;
  }
  const titleNode = card.querySelector('.habit-card__title');
  const label = titleNode ? `«${titleNode.textContent.trim()}»` : 'эту привычку';
  if (!window.confirm(`Убрать ${label} в архив?`)) {
    return;
  }
  const habitId = card.dataset.habitId;
  const response = await fetch(`/api/habits/${habitId}/event/`, {
    method: 'DELETE',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': getCookie('csrftoken'),
    },
    body: JSON.stringify({
      scope: 'this_and_future',
      event_date: getTodayIso(),
    }),
  });
  if (response.ok) {
    card.remove();
  }
}

export function initHabitDeletes() {
  document.addEventListener('click', (event) => {
    const button = event.target.closest('.habit-card__delete');
    if (button) {
      handleDelete(button);
    }
  });
}
