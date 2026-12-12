import { initAtomSplash } from './atom-splash.js';
import { initHabitToggles } from './habit-toggle.js';
import { registerServiceWorker } from './pwa.js';

initAtomSplash();
initHabitToggles();
registerServiceWorker();
