const BACKEND_URL = "http://127.0.0.1:8000";

// ===============================
// ASSESSMENT UPLOAD
// ===============================
async function uploadAssessment() {
    const userId = document.getElementById("user_id")?.value || "demo_user";
    const sentence = document.getElementById("sentence")?.value || "";
    const audioFile = document.getElementById("audio")?.files?.[0];

    if (!audioFile) {
        alert("Please upload an audio file");
        return;
    }

    const formData = new FormData();
    formData.append("user_id", userId);
    formData.append("sentence", sentence);
    formData.append("audio", audioFile);

    try {
        const response = await fetch(`${BACKEND_URL}/assessment/upload`, {
            method: "POST",
            body: formData
        });

        if (!response.ok) {
            throw new Error("Backend returned an error");
        }

        const data = await response.json();
        console.log("Backend response:", data);

        // ---------- STORE RESULTS ----------
        localStorage.setItem("assessment_id", data.assessment_id || "");
        localStorage.setItem("pronunciation", data.pronunciation || 0);
        localStorage.setItem("fluency", data.fluency || 0);
        localStorage.setItem("clarity", data.clarity || 0);
        localStorage.setItem("overall", data.overall || 0);
        localStorage.setItem("feedback", data.feedback || "");
        localStorage.setItem("spoken_text", data.spoken_text || "");

        // ---------- REDIRECT ----------
        window.location.href = "results.html";

    } catch (err) {
        console.error("Upload error:", err);
        alert("Backend not reachable or error occurred.");
    }
}
