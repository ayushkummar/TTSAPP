import { useApp } from "../../context/AppContext";

function TextPreview() {
  const { appState } = useApp();

  return (
    <div className="bg-slate-900 rounded-2xl p-6 mt-6">

      <h2 className="text-xl font-semibold mb-4">
        📝 Extracted Text
      </h2>

      <textarea
        value={appState.extractedText}
        readOnly
        className="
          w-full
          h-80
          bg-slate-800
          rounded-xl
          p-4
          resize-none
          outline-none
        "
      />

    </div>
  );
}

export default TextPreview;