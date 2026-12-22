import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import wave

from wav_report import describe


class WaveTests(unittest.TestCase):
    def test_stereo_duration(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "tone.wav"
            with wave.open(str(path), "wb") as audio:
                audio.setparams((2, 2, 8000, 0, "NONE", "not compressed"))
                audio.writeframes(bytes(16000))
            report = describe(path)
            self.assertEqual(report["duration_seconds"], .5)
            self.assertEqual(report["channels"], 2)

    def test_missing_file_report(self):
        result = subprocess.run([sys.executable, "wav_report.py", "missing.wav"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("error", json.loads(result.stdout)[0])
