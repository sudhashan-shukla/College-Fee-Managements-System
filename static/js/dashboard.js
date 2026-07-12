// Dashboard specific charts or interactions
// Already integrated with Chart.js in admin dashboard// dashboard.js - Admin dashboard charts
document.addEventListener('DOMContentLoaded', function() {
    // Fee Collection Trend Chart
    const feeCtx = document.getElementById('feeChart');
    if (feeCtx) {
        new Chart(feeCtx, {
            type: 'line',
            data: {
                labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul'],
                datasets: [{
                    label: 'Fees Collected (₹)',
                    data: [15000, 22000, 28000, 45000, 39000, 60000, 72000],
                    borderColor: 'rgba(13, 110, 253, 1)',
                    backgroundColor: 'rgba(13, 110, 253, 0.1)',
                    tension: 0.2,
                    fill: true
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { display: true }
                },
                scales: {
                    y: { beginAtZero: true }
                }
            }
        });
    }

    // Scholarship Distribution (Pie Chart)
    const schCtx = document.getElementById('scholarshipChart');
    if (schCtx) {
        new Chart(schCtx, {
            type: 'doughnut',
            data: {
                labels: ['Approved', 'Pending', 'Rejected'],
                datasets: [{
                    data: [30, 15, 5],
                    backgroundColor: ['#198754', '#ffc107', '#dc3545'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { position: 'bottom' }
                }
            }
        });
    }

    // Student Enrollment Trend (Bar Chart)
    const studentCtx = document.getElementById('studentChart');
    if (studentCtx) {
        new Chart(studentCtx, {
            type: 'bar',
            data: {
                labels: ['CS', 'EE', 'ME', 'CE', 'ECE'],
                datasets: [{
                    label: 'Students',
                    data: [120, 80, 95, 60, 70],
                    backgroundColor: ['#0d6efd', '#6c757d', '#198754', '#ffc107', '#dc3545']
                }]
            },
            options: {
                responsive: true,
                plugins: { legend: { display: false } },
                scales: { y: { beginAtZero: true } }
            }
        });
    }
});