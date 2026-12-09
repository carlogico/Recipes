// Mixed fraction ("1 1/2"), fraction ("3/4"), or whole/decimal number ("1.5").
const AMOUNT = /\b(\d+)\s+(\d+)\/(\d+)|\b(\d+)\/(\d+)|\b\d+(?:\.\d+)?/g;

function parseAmount(match, whole, num, den, fracNum, fracDen) {
    if (whole) return parseFloat(whole) + num / den;
    if (fracNum) return fracNum / fracDen;
    return parseFloat(match);
}

function formatAmount(val) {
    return Number.isInteger(val) ? val : val.toFixed(2);
}

document.addEventListener('DOMContentLoaded', () => {
    const multiplyButton = document.getElementById('multiply-btn');
    if (!multiplyButton) return; // page has no multiplier

    const amounts = document.querySelectorAll('.amnt');
    amounts.forEach((span) => { span.dataset.originalText = span.textContent; });

    multiplyButton.addEventListener('click', () => {
        const multiplier = parseFloat(document.getElementById('multiplier').value);
        if (isNaN(multiplier)) {
            alert('Please enter a valid multiplier');
            return;
        }
        amounts.forEach((span) => {
            span.textContent = span.dataset.originalText.replace(
                AMOUNT, (...m) => formatAmount(parseAmount(...m) * multiplier));
        });
    });

    document.getElementById('reset-btn').addEventListener('click', () => {
        amounts.forEach((span) => { span.textContent = span.dataset.originalText; });
    });
});
