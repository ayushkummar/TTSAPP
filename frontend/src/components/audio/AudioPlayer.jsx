import { useApp } from "../../context/AppContext";

function AudioPlayer() {

    const { appState } = useApp();

    console.log("========== AudioPlayer ==========");
    console.log(appState);
    console.log("Audio URL:", appState.audioUrl);

    if (!appState.audioUrl)
        return (
            <div className="bg-red-900 mt-8 p-5 rounded-xl">
                <h2>No audio available yet.</h2>
            </div>
        );

    return (

        <div className="bg-slate-900 rounded-2xl p-6 mt-8">

            <h2 className="text-xl font-semibold mb-5">
                Generated Audio
            </h2>

            <audio
                controls
                className="w-full"
                src={`http://127.0.0.1:8000${appState.audioUrl}`}
            />

            <a
                href={`http://127.0.0.1:8000${appState.audioUrl}`}
                download
                className="inline-block mt-5 bg-cyan-600 hover:bg-cyan-700 px-5 py-3 rounded-xl"
            >
                Download Audio
            </a>

        </div>

    );

}

export default AudioPlayer;