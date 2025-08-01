document.getElementById('prediction-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    console.log('Form submitted'); // Debugging
    
    const formData = {
        pregnancies: document.getElementById('pregnancies').value,
        glucose: document.getElementById('glucose').value,
        bloodPressure: document.getElementById('bloodPressure').value,
        skinThickness: document.getElementById('skinThickness').value,
        insulin: document.getElementById('insulin').value,
        bmi: document.getElementById('bmi').value,
        dpf: document.getElementById('dpf').value,
        age: document.getElementById('age').value
    };
    console.log('Form data:', formData); // Debugging
    
    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        console.log('Response status:', response.status); // Debugging
        
        const result = await response.json();
        console.log('Response data:', result); // Debugging
        
        if (response.ok) {
            document.getElementById('result').innerHTML = `
                Prediction: ${result.message}<br>
                Probability of Diabetes: ${(result.probability * 100).toFixed(2)}%
            `;
        } else {
            document.getElementById('result').innerHTML = `Error: ${result.error}`;
        }
    } catch (error) {
        console.log('Error:', error); // Debugging
        document.getElementById('result').innerHTML = `Error: ${error.message}`;
    }
});