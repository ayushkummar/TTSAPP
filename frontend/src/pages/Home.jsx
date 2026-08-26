import Navbar from "../components/common/Navbar";
import Hero from "../components/common/Hero";
import UploadCard from "../components/uploads/UploadCard";
import LanguageSelector from "../components/language/LanguageSelector";
import TextPreview from "../components/text/TextPreview";
import AudioPlayer from "../components/audio/AudioPlayer";
import VoiceSelector from "../components/voice/VoiceSelector";
import GenerateButton from "../components/common/GenerateButton";

function Home() {
  return (
    <div className="min-h-screen bg-slate-950 text-white">

      <Navbar />

      <Hero />

      <main className="max-w-6xl mx-auto px-6 pb-10">

        <UploadCard />

        <LanguageSelector />

        <VoiceSelector />

        <TextPreview />

        <GenerateButton />

        <AudioPlayer />

      </main>

    </div>
  );
}

export default Home;