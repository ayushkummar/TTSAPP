import { useRef, useState } from "react";
import { UploadCloud } from "lucide-react";
import { useUpload } from "../../hooks/useUpload";

function UploadCard() {
  const fileInputRef = useRef(null);
  const [selectedFile, setSelectedFile] = useState(null);

  const { appState, handleUpload } = useUpload();

  const handleBrowseClick = () => {
    fileInputRef.current?.click();
  };

  const handleFileChange = (e) => {
    const file = e.target.files[0];

    if (file) {
      setSelectedFile(file);
    }
  };

  return (
    <div className="max-w-4xl mx-auto mt-20">
      <div className="border-2 border-dashed border-slate-700 rounded-3xl p-20 text-center bg-slate-900 hover:border-indigo-500 transition">

        <UploadCloud
          size={70}
          className="mx-auto text-indigo-500"
        />

        <h2 className="text-2xl font-semibold mt-6">
          Drag & Drop Files
        </h2>

        <p className="text-slate-400 mt-3">
          PDF • DOCX • TXT • Images
        </p>

        {selectedFile && (
          <div className="mt-5">
            <p className="text-green-400">
              📄 {selectedFile.name}
            </p>

            <p className="text-slate-500 text-sm">
              {(selectedFile.size / 1024).toFixed(2)} KB
            </p>
          </div>
        )}

        <div className="flex justify-center gap-5 mt-8">

          <button
            onClick={handleBrowseClick}
            className="bg-indigo-600 hover:bg-indigo-700 px-6 py-3 rounded-xl transition"
          >
            Browse
          </button>

          <button
            onClick={() => handleUpload(selectedFile)}
            disabled={!selectedFile || appState.loading}
            className={`px-6 py-3 rounded-xl transition ${
              !selectedFile || appState.loading
                ? "bg-gray-500 cursor-not-allowed"
                : "bg-green-600 hover:bg-green-700"
            }`}
          >
            {appState.loading ? "Uploading..." : "Upload"}
          </button>

        </div>

        <input
          type="file"
          ref={fileInputRef}
          className="hidden"
          accept=".pdf,.doc,.docx,.txt,.png,.jpg,.jpeg"
          onChange={handleFileChange}
        />

        {appState.error && (
          <p className="text-red-500 mt-4">
            {appState.error}
          </p>
        )}

      </div>
    </div>
  );
}

export default UploadCard;