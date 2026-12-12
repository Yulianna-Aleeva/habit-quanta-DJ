import { initAtomSplash } from './atom-splash.js';
import { initHabitCreateForm } from './habit-create.js';
import { initHabitToggles } from './habit-toggle.js';
import { initImpulsePinForm } from './impulse-pin.js';
import { registerServiceWorker } from './pwa.js';

initAtomSplash();
initHabitCreateForm();
initHabitToggles();
initImpulsePinForm();
registerServiceWorker();
