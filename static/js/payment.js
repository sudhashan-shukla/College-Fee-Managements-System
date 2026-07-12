// Payment form handling
document.getElementById('paymentForm')?.addEventListener('submit', function(e) {
    const amount = document.getElementById('amount');
    if (parseFloat(amount.value) <= 0) {
        alert('Please enter a valid amount.');
        e.preventDefault();
    }
});