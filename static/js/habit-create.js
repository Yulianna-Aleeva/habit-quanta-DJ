import { getCookie } from './cookies.js';

async function submitHabitCreate(form) {
  const titleInput = form.querySelector('input[name=\'title\']');
  const timeInput = form.querySelector('input[name=\'scheduled_start\']');
  const statusNode = form.querySelector('.habit-create__status');
  const title = titleInput ? titleInput.value.trim() : '';
  if (!title) {
    return;
  }
  const payload = { title };
  if (timeInput && timeInput.value) {
    payload.scheduled_start = timeInput.value;
  }
  const response = await fetch('/api/habits/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': getCookie('csrftoken'),
    },
    body: JSON.stringify(payload),
  });
  if (response.ok) {
    window.location.reload();
    return;
  }
  if (statusNode) {
    statusNode.textContent = 'Не удалось добавить привычку.';
  }
}

export function initHabitCreateForm() {
  const form = document.getElementById('habit-create-form');
  if (!form) {
    return;
  }
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    submitHabitCreate(form);
  });
}
