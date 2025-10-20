// Toggle password visibility
document.getElementById('togglePassword').addEventListener('click', function() {
    const passwordInput = document.getElementById('password');
    const eyeIcon = document.getElementById('eyeIcon');
    
    if (passwordInput.type === 'password') {
        passwordInput.type = 'text';
        eyeIcon.classList.remove('bi-eye');
        eyeIcon.classList.add('bi-eye-slash');
    } else {
        passwordInput.type = 'password';
        eyeIcon.classList.remove('bi-eye-slash');
        eyeIcon.classList.add('bi-eye');
    }
});

// Real-time password checking (optional - using AJAX)
let typingTimer;
const doneTypingInterval = 500; // Wait 500ms after user stops typing

document.getElementById('password').addEventListener('keyup', function() {
    clearTimeout(typingTimer);
    const password = this.value;
    
    if (password.length > 0) {
        typingTimer = setTimeout(function() {
            checkPasswordRealtime(password);
        }, doneTypingInterval);
    } else {
        document.getElementById('results').style.display = 'none';
    }
});

function checkPasswordRealtime(password) {
    fetch('/api/check', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ password: password })
    })
    .then(response => response.json())
    .then(data => {
        updateResults(data);
    })
    .catch(error => {
        console.error('Error:', error);
    });
}

function updateResults(result) {
    const resultsDiv = document.getElementById('results');
    
    // Build criteria list
    const criteriaHTML = `
        <li class="${result.criteria.length ? 'text-success' : 'text-muted'}">
            <i class="bi bi-${result.criteria.length ? 'check-circle-fill' : 'circle'}"></i>
            At least 8 characters
        </li>
        <li class="${result.criteria.uppercase ? 'text-success' : 'text-muted'}">
            <i class="bi bi-${result.criteria.uppercase ? 'check-circle-fill' : 'circle'}"></i>
            Contains uppercase letters
        </li>
        <li class="${result.criteria.lowercase ? 'text-success' : 'text-muted'}">
            <i class="bi bi-${result.criteria.lowercase ? 'check-circle-fill' : 'circle'}"></i>
            Contains lowercase letters
        </li>
        <li class="${result.criteria.numbers ? 'text-success' : 'text-muted'}">
            <i class="bi bi-${result.criteria.numbers ? 'check-circle-fill' : 'circle'}"></i>
            Contains numbers
        </li>
        <li class="${result.criteria.special ? 'text-success' : 'text-muted'}">
            <i class="bi bi-${result.criteria.special ? 'check-circle-fill' : 'circle'}"></i>
            Contains special characters
        </li>
    `;
    
    // Build feedback list
    let feedbackHTML = '';
    if (result.feedback && result.feedback.length > 0) {
        feedbackHTML = '<ul class="mb-0">';
        result.feedback.forEach(msg => {
            feedbackHTML += `<li>${msg}</li>`;
        });
        feedbackHTML += '</ul>';
    }
    
    resultsDiv.innerHTML = `
        <hr class="my-4">
        
        <!-- Strength Indicator -->
        <div class="mb-3">
            <div class="d-flex justify-content-between mb-2">
                <span class="fw-bold">Strength:</span>
                <span class="badge bg-${result.color} fs-6">
                    ${result.strength} (${result.score}/100)
                </span>
            </div>
            <div class="progress" style="height: 20px;">
                <div class="progress-bar bg-${result.color}" 
                     role="progressbar" 
                     style="width: ${result.score}%;" 
                     aria-valuenow="${result.score}" 
                     aria-valuemin="0" 
                     aria-valuemax="100">
                </div>
            </div>
        </div>
        
        <!-- Criteria Checklist -->
        <div class="card mb-3">
            <div class="card-body">
                <h6 class="card-title fw-bold">
                    <i class="bi bi-list-check"></i> Password Requirements
                </h6>
                <ul class="list-unstyled mb-0">
                    ${criteriaHTML}
                </ul>
            </div>
        </div>
        
        <!-- Feedback Messages -->
        ${feedbackHTML ? `
        <div class="card">
            <div class="card-body">
                <h6 class="card-title fw-bold">
                    <i class="bi bi-lightbulb"></i> Suggestions
                </h6>
                ${feedbackHTML}
            </div>
        </div>
        ` : ''}
    `;
    
    resultsDiv.style.display = 'block';
}
