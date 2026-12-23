document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('heartDiseaseForm');
    const predictionResult = document.getElementById('predictionResult');

    form.addEventListener('submit', function (event) {
        event.preventDefault();

        // Gather form data
        const formData = new FormData(form);

        // Make POST request to Flask server
        fetch('/predict2', {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            // Determine background color based on prediction result
            const backgroundColor = data.prediction === 1 ? '#8d070d ' : '#0771ab ';

            // Display prediction result with dynamic background color
            const predictionMessage = data.prediction === 1 ? 'Heart Disease Detected' : 'No Heart Disease Detected';
            predictionResult.style.backgroundColor = backgroundColor;
            predictionResult.innerHTML = `
                <p style="color: white;">Prediction: ${predictionMessage.toUpperCase()}</p>
            `;
            predictionResult.classList.remove('hidden');
        })
        .catch(error => {
            console.error('Error:', error);
        });
    });
});
