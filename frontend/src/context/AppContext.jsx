import { createContext, useContext, useState } from "react";

const AppContext = createContext();

export function AppProvider({ children }) {
  const [appState, setAppState] = useState({
    file: null,
    extractedText: "",
    detectedLanguage: "",
    targetLanguage: "en",
    selectedVoice: "female",
    audioUrl: "",
    loading: false,
    error: null,
  });

  return (
    <AppContext.Provider
      value={{ appState, setAppState }}
    >
      {children}
    </AppContext.Provider>
  );
}

export function useApp() {
  return useContext(AppContext);
}