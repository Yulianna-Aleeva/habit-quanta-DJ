import { deleteHabitForever, loadHabits, updateHabit } from './storage.js';

function renderArchive() {
  const container = document.getElementById('archive-list');
  container.textContent = '';
  const habits = loadHabits().filter((item) => !item.isActive);
  if (!habits.length) {
    const empty = document.createElement('p');
    empty.textContent = 'В архиве пока пусто.';
    container.append(empty);
    return;
  }

  for (const habit of habits) {
    const card = document.createElement('article');
    card.className = 'habit-card';

    const info = document.createElement('div');
    const title = document.createElement('p');
    title.className = 'habit-card__title';
    title.textContent = habit.title;
    info.append(title);

    const actions = document.createElement('div');
    actions.className = 'habit-card__actions';

    const restoreButton = document.createElement('button');
    restoreButton.type = 'button';
    restoreButton.textContent = 'Вернуть';
    restoreButton.addEventListener('click', () => {
      updateHabit(habit.id, { isActive: true });
      renderArchive();
    });

    const purgeButton = document.createElement('button');
    purgeButton.type = 'button';
    purgeButton.className = 'habit-card__purge';
    purgeButton.textContent = 'Удалить навсегда';
    purgeButton.addEventListener('click', () => {
      if (!window.confirm(`Удалить «${habit.title}» навсегда вместе с историей?`)) {
        return;
      }
      deleteHabitForever(habit.id);
      renderArchive();
    });

    actions.append(restoreButton, purgeButton);
    card.append(info, actions);
    container.append(card);
  }
}

renderArchive();
