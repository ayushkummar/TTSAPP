import { useApp } from "../../context/AppContext";

function VoiceSelector() {
  const { appState, setAppState } = useApp();

  return (
    <div className="bg-slate-900 rounded-2xl p-6 mt-6">

      <h2 className="text-xl font-semibold mb-4">
        🎤 Voice
      </h2>

      <select
        value={appState.selectedVoice}
        onChange={(e) =>
          setAppState(prev => ({
            ...prev,
            selectedVoice: e.target.value
          }))
        }
        className="w-full bg-slate-800 p-4 rounded-xl"
      >
        <option value="female">Female</option>
        <option value="male">Male</option>
      </select>

    </div>
  );
}

export default VoiceSelector;
