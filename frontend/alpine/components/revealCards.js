export default (allowMultiple = 0) => ({
  openCards: [],
  allowMultiple: allowMultiple === 1,
  
  toggle(index) {
    if (this.allowMultiple) {
      // Allow multiple cards open
      if (this.openCards.includes(index)) {
        this.openCards = this.openCards.filter(i => i !== index);
      } else {
        this.openCards.push(index);
      }
    } else {
      // Accordion mode - only one open at a time
      if (this.openCards.includes(index)) {
        this.openCards = [];
      } else {
        this.openCards = [index];
      }
    }
  },
  
  isOpen(index) {
    return this.openCards.includes(index);
  },
  
  closeAll() {
    this.openCards = [];
  },
});
