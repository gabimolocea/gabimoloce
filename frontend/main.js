import './styles.css';
import Alpine from 'alpinejs';
import slides from './alpine/components/slides.js';
import revealCards from './alpine/components/revealCards.js';

// Register Alpine components
Alpine.data('slides', slides);
Alpine.data('revealCards', revealCards);

// Start Alpine
window.Alpine = Alpine;
Alpine.start();
