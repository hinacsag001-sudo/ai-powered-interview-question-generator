function copyQuestions() {

    const questions =
        document.getElementById("questionContainer").innerText;

    navigator.clipboard.writeText(questions)
    .then(() => {

        alert("✅ Questions copied successfully!");

    })
    .catch(() => {

        alert("❌ Failed to copy questions.");
        function showLoading() {

    document.getElementById("loading").style.display = "block";

    document.getElementById("generateBtn").disabled = true;

    document.getElementById("generateBtn").innerHTML =
        "Generating...";

}

    });

}