document.addEventListener('DOMContentLoaded', function() {
    const uploadInput = document.getElementById('upload');
    const previewImg = document.getElementById('preview');
    const resultContainer = document.getElementById('result-container');
    const resultText = document.getElementById('result');

    uploadInput.addEventListener('change', function(event) {
        const file = event.target.files[0];
        if (file) {
            const reader = new FileReader();
            reader.onload = function(e) {
                previewImg.src = e.target.result;
            };
            reader.readAsDataURL(file);
            resultContainer.classList.add('hidden');
        }
    });

    const predictButton = document.getElementById('predict-btn');
    predictButton.addEventListener('click', function() {
        const formData = new FormData();
        const file = uploadInput.files[0];
        if (!file) {
            alert('Please select an image.');
            return;
        }
        formData.append('file', file);

        fetch('/predict3', {
            method: 'POST',
            body: formData
        })

        .then(async response => {
            var json_data = await response.json()


            if (response.status !== 200){
                resultText.textContent = `Error: ${json_data.result}`;
                resultContainer.classList.remove('hidden');
                return;
            }

            resultText.textContent = `Prediction is : ${json_data.result}`;
            resultText.style.color = 'black';
            resultContainer.classList.remove('hidden');

        })
        .catch(error => {
            resultText.textContent = `Error: ${error.message}`;
            resultContainer.classList.remove('hidden');
        });
    });
});
