document.addEventListener('DOMContentLoaded', function() {
    // === Theme Toggle ===
    const themeSwitch = document.getElementById('themeSwitch');
    const themeIcon = document.getElementById('themeIcon');

    // Load saved theme from localStorage
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'dark') {
        document.body.classList.add('dark-theme');
        if (themeSwitch) themeSwitch.checked = true;
        if (themeIcon) themeIcon.className = 'fas fa-moon';
    } else {
        if (themeIcon) themeIcon.className = 'fas fa-sun';
    }

    // Toggle event
    if (themeSwitch) {
        themeSwitch.addEventListener('change', function() {
            if (this.checked) {
                document.body.classList.add('dark-theme');
                localStorage.setItem('theme', 'dark');
                if (themeIcon) themeIcon.className = 'fas fa-moon';
            } else {
                document.body.classList.remove('dark-theme');
                localStorage.setItem('theme', 'light');
                if (themeIcon) themeIcon.className = 'fas fa-sun';
            }
        });
    }

    // === Auto-dismiss alerts after 5 seconds ===
    document.querySelectorAll('.alert').forEach(alert => {
        setTimeout(() => {
            const closeBtn = alert.querySelector('.btn-close');
            if (closeBtn) closeBtn.click();
        }, 5000);
    });

    // === Confirm delete actions ===
    document.querySelectorAll('.confirm-delete').forEach(btn => {
        btn.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this item?')) {
                e.preventDefault();
            }
        });
    });

    // === DataTables initialization (if jQuery is loaded) ===
    if (typeof $.fn !== 'undefined' && typeof $.fn.DataTable !== 'undefined') {
        document.querySelectorAll('.datatable').forEach(table => {
            $(table).DataTable({
                pageLength: 10,
                responsive: true,
                language: { search: "_INPUT_", searchPlaceholder: "Search..." }
            });
        });
    }
});