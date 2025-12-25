// main.js

function correctGrammar() {
    const input = document.getElementById("inputText").value;
    const output = document.getElementById("outputText");
    const copyBtn = document.getElementById("copyBtn");

    // Handle empty input
    if (!input.trim()) {
        output.innerText = "Please enter some text.";
        copyBtn.disabled = true; // Disable copy button
        return;
    }

    // Show loading state
    output.innerText = "Correcting... ⏳";
    copyBtn.disabled = true;

    fetch("/correct", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: input })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            // Display server-side error (e.g., >10 sentences)
            output.innerText = data.error;
            copyBtn.disabled = true;
        } else if (data.corrected) {
            // Display corrected text, preserve newlines
            output.innerText = data.corrected.replace(/\. /g, ".\n");
            copyBtn.disabled = false;
        } else {
            // Fallback for unexpected responses
            output.innerText = "Unexpected response from server.";
            copyBtn.disabled = true;
        }
    })
    .catch(() => {
        output.innerText = "Server error.";
        copyBtn.disabled = true;
    });
}

// Copy button functionality
function copyCorrectedText() {
    const output = document.getElementById("outputText").innerText;
    const copyBtn = document.getElementById("copyBtn");

    if (!output.trim() || output === "Correcting... ⏳") {
        alert("Nothing to copy!");
        return;
    }

    navigator.clipboard.writeText(output)
        .then(() => {
            // Temporary tooltip effect
            const originalText = copyBtn.innerText;
            copyBtn.innerText = "Copied!";
            setTimeout(() => { copyBtn.innerText = originalText; }, 1500);
        })
        .catch(() => {
            alert("Failed to copy text.");
        });
}
