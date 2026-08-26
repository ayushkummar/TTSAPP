import { useState } from "react";
import API from "../../services/api";
import { useApp } from "../../context/AppContext";

function GenerateButton() {

    const { appState, setAppState } = useApp();
    const [loading, setLoading] = useState(false);

    const handleGenerate = async () => {

        if (!appState.extractedText || appState.extractedText.trim() === "") {
            alert("Please upload a document first.");
            return;
        }

        try {

            setLoading(true);

            console.log("Sending text to backend...");

            const response = await API.post("/generate-audio", {
                text: appState.extractedText
            });

            console.log("Backend Response:", response.data);

            if (!response.data || !response.data.audio_url) {
                throw new Error("Backend did not return an audio URL.");
            }

            setAppState(prev => ({
                ...prev,
                audioUrl: response.data.audio_url
            }));

            console.log("Audio URL:", response.data.audio_url);

            alert("Audio generated successfully!");

        } catch (error) {

            console.error("Generate Audio Error:", error);

            if (error.response) {
                console.error("Backend Error:", error.response.data);
                alert(error.response.data.detail || "Audio generation failed.");
            }
            else if (error.request) {
                console.error("No response received:", error.request);
                alert("Unable to connect to the backend.");
            }
            else {
                console.error(error.message);
                alert(error.message);
            }

        } finally {
            setLoading(false);
        }
    };

    return (

        <div className="flex justify-center mt-8">

            <button
                onClick={handleGenerate}
                disabled={loading}
                className={`px-6 py-3 rounded-xl font-semibold transition-all duration-300 ${
                    loading
                        ? "bg-slate-600 cursor-not-allowed"
                        : "bg-cyan-600 hover:bg-cyan-700 hover:scale-105"
                }`}
            >
                {loading ? "Generating Audio..." : "Generate Audio"}
            </button>

        </div>

    );

}

export default GenerateButton;