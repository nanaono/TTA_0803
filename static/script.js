document.addEventListener('DOMContentLoaded', () => {
    const bmiForm = document.getElementById('bmiForm');
    const heightInput = document.getElementById('height');
    const weightInput = document.getElementById('weight');
    const calcBtn = document.getElementById('calcBtn');
    const errorMessage = document.getElementById('errorMessage');

    const placeholderState = document.getElementById('placeholderState');
    const resultContent = document.getElementById('resultContent');

    const categoryBadge = document.getElementById('categoryBadge');
    const bmiScore = document.getElementById('bmiScore');
    const gaugePointer = document.getElementById('gaugePointer');
    const idealWeight = document.getElementById('idealWeight');
    const healthTip = document.getElementById('healthTip');

    // Quick adjuster button handler
    window.adjustValue = function(inputId, delta) {
        const input = document.getElementById(inputId);
        if (!input) return;
        
        let currentVal = parseFloat(input.value) || (inputId === 'height' ? 170 : 65);
        let newVal = Math.max(1, currentVal + delta);
        input.value = Math.round(newVal * 10) / 10;
        
        // Trigger input event for real-time validation feedback if needed
        input.dispatchEvent(new Event('input'));
    };

    // Form Submission Handler
    bmiForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const height = heightInput.value.trim();
        const weight = weightInput.value.trim();

        if (!height || !weight) {
            showError('키와 몸무게를 모두 입력해 주세요.');
            return;
        }

        hideError();
        setLoading(true);

        try {
            const response = await fetch('/api/bmi', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ height, weight })
            });

            const data = await response.json();

            if (!data.success) {
                showError(data.error || '계산 중 오류가 발생했습니다.');
                return;
            }

            renderResult(data);

        } catch (err) {
            console.error('BMI Calculation Error:', err);
            showError('서버와의 통신에 실패했습니다. 다시 시도해 주세요.');
        } finally {
            setLoading(false);
        }
    });

    function renderResult(data) {
        // Hide placeholder and show result container
        placeholderState.classList.add('hidden');
        resultContent.classList.remove('hidden');

        // Update BMI Score with counter animation
        animateValue(bmiScore, 0, data.bmi, 600);

        // Update Badge
        categoryBadge.textContent = data.category;
        categoryBadge.className = `badge ${data.badge_class}`;

        // Gauge pointer position (0% ~ 100%)
        const targetPercent = Math.max(2, Math.min(98, data.gauge_percent));
        gaugePointer.style.left = `${targetPercent}%`;

        // Details
        idealWeight.textContent = data.ideal_weight_range;
        healthTip.textContent = data.description;
    }

    function animateValue(element, start, end, duration) {
        let startTimestamp = null;
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);
            const currentVal = (progress * (end - start) + start).toFixed(1);
            element.textContent = currentVal;
            if (progress < 1) {
                window.requestAnimationFrame(step);
            }
        };
        window.requestAnimationFrame(step);
    }

    function setLoading(isLoading) {
        if (isLoading) {
            calcBtn.disabled = true;
            calcBtn.querySelector('span').textContent = '계산 중...';
        } else {
            calcBtn.disabled = false;
            calcBtn.querySelector('span').textContent = 'BMI 계산하기';
        }
    }

    function showError(msg) {
        errorMessage.textContent = msg;
        errorMessage.classList.remove('hidden');
    }

    function hideError() {
        errorMessage.classList.add('hidden');
        errorMessage.textContent = '';
    }
});
