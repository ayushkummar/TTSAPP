import { motion } from "framer-motion";

function Hero() {
  return (

    <motion.section
      initial={{ opacity: 0, y: 40 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.7 }}

      className="text-center mt-20"
    >

      <h1 className="text-6xl font-extrabold">

        

        <span className="text-cyan-500">
          {" "}Multilingual TTS
        </span>

      </h1>

      <p className="mt-6 text-slate-400 text-lg max-w-2xl mx-auto">

        Convert PDFs, Images, DOCX and Text files into
        natural sounding speech in multiple languages.

      </p>

    </motion.section>

  );
}

export default Hero;