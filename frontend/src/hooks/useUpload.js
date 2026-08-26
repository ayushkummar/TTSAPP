import { useApp } from "../context/AppContext";
import { uploadFile } from "../services/uploadService";

export function useUpload() {
  const { appState, setAppState } = useApp();

  const handleUpload = async (file) => {
    if (!file) return;

    try {
      setAppState((prev) => ({
        ...prev,
        loading: true,
        error: null,
      }));

      const result = await uploadFile(file);

      setAppState((prev) => ({
        ...prev,
        file,
        extractedText: result.text || result.snippet || "",
        detectedLanguage: result.language,
        audioUrl: "",
        loading: false,
      }));
    } catch (error) {
      setAppState((prev) => ({
        ...prev,
        loading: false,
        error: error.message,
      }));
    }
  };

  return {
    appState,
    handleUpload,
  };
}