// main.js

document.addEventListener('DOMContentLoaded', function() {
  // Example: Initialize tooltips if any exist
  document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(el => {
    new bootstrap.Tooltip(el);
  });

  // Example: Log page load (for debugging)
  console.log('🛠️ Shravan ML page loaded:', window.location.pathname);
});
