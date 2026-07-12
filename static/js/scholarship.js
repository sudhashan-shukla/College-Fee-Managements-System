// Scholarship application interactions
document.querySelectorAll('.scholarship-apply').forEach(btn => {
    btn.addEventListener('click', function() {
        if (!confirm('Confirm application?')) {
            event.preventDefault();
        }
    });
});