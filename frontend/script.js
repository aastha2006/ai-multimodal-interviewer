const apiBaseUrl = "http://localhost:8000";

document.getElementById('interviewForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const imageFile = document.getElementById('image').files[0];
    const audioFile = document.getElementById('audio').files[0];

    if (!imageFile || !audioFile) {
        alert("Please select both an image and an audio file.");
        return;
    }

    // UI States
    const submitBtn = document.getElementById('submitBtn');
    const loading = document.getElementById('loading');
    const results = document.getElementById('results');

    submitBtn.disabled = true;
    loading.classList.remove('hidden');
    results.classList.add('hidden');

    const formData = new FormData();
    formData.append('image', imageFile);
    formData.append('audio', audioFile);

    try {
        const response = await fetch(`${apiBaseUrl}/interview/`, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || "Failed to process interview");
        }

        const data = await response.json();
        renderResults(data);

    } catch (error) {
        console.error("Error:", error);
        alert(`An error occurred: ${error.message}`);
    } finally {
        submitBtn.disabled = false;
        loading.classList.add('hidden');
    }
});

function renderResults(data) {
    const results = document.getElementById('results');
    results.classList.remove('hidden');

    // Populate Follow-up Question
    document.getElementById('followUpQuestion').textContent = data.follow_up_question;

    // Populate Scores
    document.getElementById('technicalDepth').textContent = data.scores.technical_depth;
    document.getElementById('clarity').textContent = data.scores.clarity;
    document.getElementById('understanding').textContent = data.scores.implementation_understanding;
    document.getElementById('originality').textContent = data.scores.originality;

    // Populate Gaps
    const gapsList = document.getElementById('gapsDetected');
    gapsList.innerHTML = '';
    if (data.gaps_detected && data.gaps_detected.length > 0) {
        data.gaps_detected.forEach(gap => {
            const li = document.createElement('li');
            li.textContent = gap;
            gapsList.appendChild(li);
        });
    } else {
        gapsList.innerHTML = '<li>None detected. Excellent coverage!</li>';
    }

    // Populate Strengths
    const strengthsList = document.getElementById('strengths');
    strengthsList.innerHTML = '';
    data.strengths.forEach(s => {
        const li = document.createElement('li');
        li.textContent = s;
        strengthsList.appendChild(li);
    });

    // Populate Weaknesses
    const weaknessesList = document.getElementById('weaknesses');
    weaknessesList.innerHTML = '';
    data.weaknesses.forEach(w => {
        const li = document.createElement('li');
        li.textContent = w;
        weaknessesList.appendChild(li);
    });

    // Populate Feedback
    document.getElementById('feedbackText').textContent = data.feedback;

    // Populate Details (hidden by default)
    document.getElementById('extractedContext').textContent = data.extracted_context;
    document.getElementById('transcriptText').textContent = data.transcript;

    // Scroll to results
    results.scrollIntoView({ behavior: 'smooth' });
}

function toggleDetails() {
    const details = document.getElementById('fullDetails');
    details.classList.toggle('hidden');
}
