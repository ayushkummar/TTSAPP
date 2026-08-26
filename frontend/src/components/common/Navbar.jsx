import { Volume2 } from "lucide-react";

function Navbar() {
  return (
    <nav className="w-full px-10 py-6 flex justify-between items-center">

      <div className="flex items-center gap-3">
        <Volume2 size={30} className="text-cyan-500" />

        <h1 className="text-2xl font-bold">
          Multilingual TTS
        </h1>
      </div>

      <button className="bg-cyan-600 hover:bg-cyan-700 transition px-5 py-2 rounded-xl">
        GitHub
      </button>

    </nav>
  );
}

export default Navbar;