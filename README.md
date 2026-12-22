# WAV Batch Report

Inspect a batch of local PCM WAV files before a media import. The JSON report lists the sample rate, channels, bit depth, frame count, and duration in seconds. The tool uses header metadata and leaves files untouched.

Clone the repository and run with Python 3.10 or later. No dependencies are required.

    python -c "import wave; f=wave.open('silence.wav','wb'); f.setparams((1,2,8000,0,'NONE','not compressed')); f.writeframes(bytes(16000)); f.close()"
    python -B wav_report.py silence.wav

The sample reports 1 second of mono audio at 8000 Hz. Pass multiple paths to check a batch. An unreadable or unsupported file gets an error entry and makes the command exit with status 1.

Run tests with `python -B -m unittest -v`.
