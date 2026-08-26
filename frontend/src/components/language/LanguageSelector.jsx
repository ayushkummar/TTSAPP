import { useApp } from "../../context/AppContext";

function LanguageSelector() {
  const { appState } = useApp();

  const languageNames = {
    en: "English",
    hi: "Hindi",
    mr: "Marathi",
    fr: "French",
    de: "German",
    es: "Spanish",
  };

  return (
    <div className="bg-slate-900 rounded-2xl p-6 mt-6">
      <h2 className="text-xl font-semibold mb-4">
        🌍 Detected Language
      </h2>

      <div className="bg-slate-800 rounded-xl p-4">
        {languageNames[appState.detectedLanguage] ??
          appState.detectedLanguage ??
          "No language detected"}
      </div>
    </div>
  );
}

export default LanguageSelector;