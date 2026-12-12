function getCookie(name) {
  const match = document.cookie.match(new RegExp(`(^|; )${name}=([^;]*)`));
  return match ? decodeURIComponent(match[2]) : '';
}

async function submitImpulsePin(form) {
  const input = form.querySelector('input[name="pin"]');
  const statusNode = form.querySelector('.impulse-pin__status');
  if (!input) {
    return;
  }
  const response = await fetch('/api/users/pins/verify/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': getCookie('csrftoken'),
    },
    body: JSON.stringify({
      type: 'impulse',
      pin: input.value.trim(),
    }),
  });
  if (!response.ok) {
    return;
  }
  const data = await response.json();
  if (data.is_valid) {
    window.location.reload();
    return;
  }
  if (statusNode) {
    statusNode.textContent = 'Неверный PIN-код.';
  }
}

export function initImpulsePinForm() {
  const form = document.getElementById('impulse-pin-form');
  if (!form) {
    return;
  }
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    submitImpulsePin(form);
  });
}
