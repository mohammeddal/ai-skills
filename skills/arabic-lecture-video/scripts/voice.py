"""Synthesize speech locally or decode an instructor's recording."""

import ctypes
from pathlib import Path
import shutil
import subprocess


def find_ffmpeg():
    binary = shutil.which("ffmpeg")
    if binary:
        return binary
    try:
        from imageio_ffmpeg import get_ffmpeg_exe
    except ImportError as error:
        raise RuntimeError("Install imageio-ffmpeg or make ffmpeg available on PATH.") from error
    return get_ffmpeg_exe()


def read_recording(ffmpeg, path):
    return subprocess.check_output([
        ffmpeg, "-v", "error", "-i", str(path), "-vn", "-ac", "1",
        "-ar", "24000", "-f", "s16le", "-",
    ])


class Voice:
    def __init__(self, language, rate):
        executable = shutil.which("espeak-ng")
        if executable:
            self.executable = executable
            self.language = language
            self.rate = rate
            return

        self.executable = None
        try:
            import espeakng_loader
        except ImportError as error:
            raise RuntimeError("Install espeakng-loader or supply a voice recording.") from error
        library = espeakng_loader.load_library()
        library.espeak_Initialize.argtypes = [
            ctypes.c_int, ctypes.c_int, ctypes.c_char_p, ctypes.c_int,
        ]
        data_directory = Path(espeakng_loader.get_data_path()).parent
        sample_rate = library.espeak_Initialize(2, 0, str(data_directory).encode(), 0)
        if sample_rate <= 0:
            raise RuntimeError("The speech engine could not load its voice data.")
        self.sample_rate = sample_rate
        self.library = library
        library.espeak_SetVoiceByName.argtypes = [ctypes.c_char_p]
        if library.espeak_SetVoiceByName(language.encode()) != 0:
            raise RuntimeError(f"Speech voice unavailable for {language}.")
        library.espeak_SetParameter(1, rate, 0)
        library.espeak_Synth.argtypes = [
            ctypes.c_char_p, ctypes.c_size_t, ctypes.c_uint, ctypes.c_int,
            ctypes.c_uint, ctypes.c_uint, ctypes.c_void_p, ctypes.c_void_p,
        ]
        synth_callback = ctypes.CFUNCTYPE(
            ctypes.c_int, ctypes.POINTER(ctypes.c_short), ctypes.c_int, ctypes.c_void_p,
        )
        self.samples = []

        @synth_callback
        def collect(samples, count, _events):
            if samples and count > 0:
                self.samples.append(ctypes.string_at(samples, count * 2))
            return 0

        self.callback = collect
        library.espeak_SetSynthCallback.argtypes = [synth_callback]
        library.espeak_SetSynthCallback(self.callback)

    def speak(self, text, destination):
        if self.executable:
            subprocess.run([
                self.executable, "-v", self.language, "-s", str(self.rate),
                "-w", str(destination), "--stdin",
            ], input=text.encode("utf-8"), check=True)
            return

        import wave

        self.samples.clear()
        speech = text.encode("utf-8")
        if self.library.espeak_Synth(speech, len(speech) + 1, 0, 1, 0, 1, None, None) != 0:
            raise RuntimeError("Speech synthesis failed.")
        self.library.espeak_Synchronize()
        pcm = b"".join(self.samples)
        if not pcm:
            raise RuntimeError("The speech engine returned no samples.")
        with wave.open(str(destination), "wb") as audio:
            audio.setparams((1, 2, self.sample_rate, 0, "NONE", "not compressed"))
            audio.writeframes(pcm)
