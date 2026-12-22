

const optimizeBtn = document.getElementById("optimizeBtn");
const copyBtn = document.getElementById("copyBtn");

const promptInput = document.getElementById("prompt");
const modeInput = document.getElementById("mode");

const statusDiv = document.getElementById("status");
const resultSection = document.getElementById("resultSection");
const optimizedPrompt = document.getElementById("optimizedPrompt");
const tokenResults = document.getElementById("tokenResults");


optimizeBtn.addEventListener("click", async () => {

    const prompt = promptInput.value.trim();
    const mode = modeInput.value;

    if (!prompt) {
        statusDiv.textContent = "Please enter a prompt.";
        return;
    }

    optimizeBtn.disabled = true;
    statusDiv.textContent = "Optimizing prompt...";
    resultSection.hidden = true;

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/optimize",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    prompt: prompt,
                    mode: mode
                })
            }
        );

        const responseText = await response.text();

        let data;

        try {
            data = JSON.parse(responseText);
        } catch {
            throw new Error("Backend returned an invalid response.");
        }

        if (!response.ok) {
            throw new Error(
                typeof data.detail === "string"
                    ? data.detail
                    : "Optimization failed."
            );
        }

        optimizedPrompt.value = data.optimized_prompt;

        tokenResults.innerHTML = `
            <p>Original tokens: ${data.token_results.original_tokens}</p>
            <p>Optimized tokens: ${data.token_results.optimized_tokens}</p>
            <p>Tokens saved: ${data.token_results.tokens_saved}</p>
            <p>Reduction: ${data.token_results.reduction_percentage}%</p>
            <p>Status: ${data.status}</p>
        `;

        resultSection.hidden = false;
        statusDiv.textContent = "Optimization completed.";

    } catch (error) {

        statusDiv.textContent = "Error: " + error.message;

    } finally {

        optimizeBtn.disabled = false;

    }

});


copyBtn.addEventListener("click", async () => {

    try {

        await navigator.clipboard.writeText(optimizedPrompt.value);
        statusDiv.textContent = "Optimized prompt copied.";

    } catch (error) {

        statusDiv.textContent = "Could not copy the prompt.";

    }

});
