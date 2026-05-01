async function analyzeText() {
    const textInput = document.getElementById('news-text').value;
    const btn = document.getElementById('analyze-btn');
    const spinner = document.getElementById('btn-spinner');
    const btnText = btn.querySelector('span');
    const resultCard = document.getElementById('result-card');
    const badge = document.getElementById('result-badge');
    const errorMsg = document.getElementById('error-message');

    // Reset UI
    resultCard.classList.add('hidden');
    errorMsg.classList.add('hidden');
    
    if (!textInput.trim()) {
        showError("Please enter some text to analyze.");
        return;
    }

    // Show loading state
    btn.disabled = true;
    spinner.style.display = 'block';
    btnText.textContent = 'Analyzing...';

    try {
        // Send request to Flask backend
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: textInput })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Something went wrong on the server.');
        }

        // Display results
        badge.textContent = data.prediction;
        badge.className = 'badge'; // Reset classes
        
        if (data.prediction === 'Fake News') {
            badge.classList.add('fake');
        } else {
            badge.classList.add('real');
        }

        resultCard.classList.remove('hidden');

    } catch (error) {
        showError(error.message);
    } finally {
        // Reset button state
        btn.disabled = false;
        spinner.style.display = 'none';
        btnText.textContent = 'Analyze News';
    }
}

function showError(message) {
    const errorMsg = document.getElementById('error-message');
    errorMsg.textContent = message;
    errorMsg.classList.remove('hidden');
}
