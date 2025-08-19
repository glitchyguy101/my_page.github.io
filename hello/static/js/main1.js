// Auto-scroll Bootstrap carousel every 5 seconds
const carouselElement = document.querySelector('.carousel');
if (carouselElement) {
  const carousel = new bootstrap.Carousel(carouselElement, {
    interval: 5000,
    ride: 'carousel'
  });
}

// Smooth scroll for anchor links (optional)
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', function (e) {
    e.preventDefault();
    const target = document.querySelector(this.getAttribute('href'));
    if (target) {
      target.scrollIntoView({
        behavior: 'smooth',
        block: 'start'
      });
    }
  });
});

// Close navbar collapse menu on link click (for mobile view)
document.querySelectorAll('.navbar-collapse .nav-link').forEach(link => {
  link.addEventListener('click', () => {
    const navbarToggler = document.querySelector('.navbar-toggler');
    const navbarCollapse = document.querySelector('.navbar-collapse');

    if (navbarToggler && navbarCollapse.classList.contains('show')) {
      navbarToggler.click(); // triggers collapse
    }
  });
});
