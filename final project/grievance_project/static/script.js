// Form submission handler
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('grievanceForm');
    if (form) {
        form.addEventListener('submit', handleFormSubmit);
    }

    // Load dashboard data if on dashboard page
    if (window.location.pathname === '/dashboard') {
        loadDashboardData();
    }
});

async function handleFormSubmit(e) {
    e.preventDefault();

    const grievanceText = document.getElementById('grievance').value;
    const loadingSection = document.getElementById('loading');
    const successSection = document.getElementById('successMessage');
    const formContainer = document.querySelector('.form-container');

    if (!grievanceText.trim()) {
        alert('Please enter a grievance description');
        return;
    }

    // Show loading
    if (formContainer) formContainer.style.display = 'none';
    if (loadingSection) loadingSection.style.display = 'block';

    try {
        const response = await fetch('/submit_grievance', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                grievance: grievanceText
            })
        });

        const data = await response.json();

        if (response.ok) {
            // Show success message
            if (loadingSection) loadingSection.style.display = 'none';
            if (successSection) {
                successSection.style.display = 'block';
                document.getElementById('successText').innerHTML = `
                    <strong>Grievance ID:</strong> #${data.id}<br>
                    <strong>Category:</strong> ${data.category}<br>
                    <strong>Confidence:</strong> ${data.confidence}<br>
                    <strong>Status:</strong> ${data.status}<br><br>
                    <a href="/result/${data.id}" class="btn btn-primary">View Full Details</a>
                `;
            }

            // Reset form
            document.getElementById('grievanceForm').reset();
        } else {
            alert('Error submitting grievance: ' + data.error);
            if (loadingSection) loadingSection.style.display = 'none';
            if (formContainer) formContainer.style.display = 'block';
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error submitting grievance. Please try again.');
        if (loadingSection) loadingSection.style.display = 'none';
        if (formContainer) formContainer.style.display = 'block';
    }
}

async function loadDashboardData() {
    try {
        const response = await fetch('/api/grievances');
        const grievances = await response.json();

        // Update statistics
        const totalCount = grievances.length;
        const pendingCount = grievances.filter(g => g.status === 'Pending').length;
        const resolvedCount = grievances.filter(g => g.status === 'Resolved').length;

        document.getElementById('total-count').textContent = totalCount;
        document.getElementById('pending-count').textContent = pendingCount;
        document.getElementById('resolved-count').textContent = resolvedCount;

        // Update table
        const tbody = document.querySelector('.grievances-table tbody');
        if (tbody && grievances.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" style="text-align: center; padding: 2rem;">No grievances found.</td></tr>';
        }

    } catch (error) {
        console.error('Error loading dashboard data:', error);
    }
}

// Utility function to format date
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}
