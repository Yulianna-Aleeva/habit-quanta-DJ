function getCookie(name) {
  const match = document.cookie.match(new RegExp(`(^|; )${name}=([^;]*)`));
  return match ? decodeURIComponent(match[2]) : '';
}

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
  if (!response.ok) {
    return;
  }
  const data = await response.json();
  const done = Boolean(data.is_completed);
  card.classList.toggle('habit-card--done', done);
  button.setAttribute('aria-pressed', String(done));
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
