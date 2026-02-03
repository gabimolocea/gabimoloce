export default () => ({
  currentSlide: 0,
  showDetails: {},
  
  init() {
    // Listen for keyboard events
    this.$el.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft') {
        this.prev();
      } else if (e.key === 'ArrowRight') {
        this.next();
      }
    });

    this.$el.addEventListener('slides:prev', () => {
      this.prev();
    });

    this.$el.addEventListener('slides:next', () => {
      this.next();
    });

    this.$el.addEventListener('slides:go', (event) => {
      if (typeof event.detail?.index === 'number') {
        this.go(event.detail.index);
      }
    });
    
    // Make element focusable for keyboard events
    this.$el.setAttribute('tabindex', '0');

    this.emitChange();
  },

  totalSlides() {
    return this.$el.querySelectorAll('[x-show*="currentSlide"]').length;
  },

  emitChange() {
    const total = this.totalSlides();
    this.$el.dispatchEvent(
      new CustomEvent('slides:change', {
        bubbles: true,
        detail: { current: this.currentSlide, total },
      })
    );
  },
  
  next() {
    const totalSlides = this.totalSlides();
    if (this.currentSlide < totalSlides - 1) {
      this.currentSlide++;
      this.emitChange();
    }
  },
  
  prev() {
    if (this.currentSlide > 0) {
      this.currentSlide--;
      this.emitChange();
    }
  },
  
  go(index) {
    const totalSlides = this.totalSlides();
    if (index >= 0 && index < totalSlides) {
      this.currentSlide = index;
      this.emitChange();
    }
  },
  
  toggleDetails(index) {
    this.showDetails[index] = !this.showDetails[index];
  },
});
