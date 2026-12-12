import { initHabitArchiveActions } from './habit-archive.js';
import { initHabitCreateForm } from './habit-create.js';
import { initHabitDeletes } from './habit-delete.js';
import { initHabitEdits } from './habit-edit.js';
import { initHabitToggles } from './habit-toggle.js';
import { initImpulsePinForm } from './impulse-pin.js';
import { registerServiceWorker } from './pwa.js';

initHabitArchiveActions();
initHabitCreateForm();
initHabitDeletes();
initHabitEdits();
initHabitToggles();
initImpulsePinForm();
registerServiceWorker();
