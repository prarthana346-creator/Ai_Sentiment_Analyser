const reviewText = document.getElementById("reviewText");
const charCount = document.getElementById("charCount");

if (reviewText && charCount) {

    reviewText.addEventListener("input", function () {

        const length = reviewText.value.length;

        charCount.textContent =
            `${length} characters`;

    });

}