// Chart.js setup (used in admin dashboard)
function initCharts() {
    // Example: fee trend chart
    const ctx = document.getElementById('feeChart');
    if (ctx) {
        new Chart(ctx, {
            type: 'line',
            data: {
                labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
                datasets: [{
                    label: 'Fees Collected (₹)',
                    data: [12000, 19000, 30000, 50000, 45000, 70000],
                    borderColor: '#0d6efd',
                    backgroundColor: 'rgba(13,110,253,0.1)',
                    tension: 0.2,
                    fill: true
                }]
            },
            options: { responsive: true, plugins: { legend: { display: true } } }
        });
    }
}
document.addEventListener('DOMContentLoaded', initCharts);