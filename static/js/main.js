import { initAtomSplash } from './atom-splash.js';
import { initHabitToggles } from './habit-toggle.js';
import { initImpulsePinForm } from './impulse-pin.js';
import { registerServiceWorker } from './pwa.js';

initAtomSplash();
initHabitToggles();
initImpulsePinForm();
registerServiceWorker();
