// Kimberley Clean-up Crew JavaScript

// Handle photo upload preview
document.addEventListener('DOMContentLoaded', function() {
    const photoInput = document.getElementById('photo');
    if (photoInput) {
        photoInput.addEventListener('change', function(e) {
            const file = e.target.files[0];
            if (file) {
                // Could add preview here
                console.log('Photo selected:', file.name);
            }
        });
    }
});