import { getCookie } from './cookies.js';

async function handleRestore(button) {
  const card = button.closest('[data-habit-id]');
  if (!card) {
    return;
  }
  const habitId = card.dataset.habitId;
  const response = await fetch(`/api/habits/${habitId}/`, {
    method: 'PATCH',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': getCookie('csrftoken'),
    },
    body: JSON.stringify({ is_active: true }),
  });
  if (response.ok) {
    card.remove();
  }
}

async function handlePurge(button) {
  const card = button.closest('[data-habit-id]');
  if (!card) {
    return;
  }
  const titleNode = card.querySelector('.habit-card__title');
  const label = titleNode ? `«${titleNode.textContent.trim()}»` : 'эту привычку';
  if (!window.confirm(`Удалить ${label} навсегда вместе с историей?`)) {
    return;
  }
  const habitId = card.dataset.habitId;
  const response = await fetch(`/api/habits/${habitId}/`, {
    method: 'DELETE',
    headers: {
      'X-CSRFToken': getCookie('csrftoken'),
    },
  });
  if (response.ok) {
    card.remove();
  }
}

export function initHabitArchiveActions() {
  document.addEventListener('click', (event) => {
    const restoreButton = event.target.closest('.habit-card__restore');
    if (restoreButton) {
      handleRestore(restoreButton);
      return;
    }
    const purgeButton = event.target.closest('.habit-card__purge');
    if (purgeButton) {
      handlePurge(purgeButton);
    }
  });
}
