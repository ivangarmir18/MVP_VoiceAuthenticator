import sounddevice as sd
import scipy.io.wavfile as wavfile
import numpy as np
import os
import time
import datetime

# Date string for file naming
dt = datetime.datetime.now().strftime("%d-%m-%Y")

class AudioRecorder:
    """
    A utility class to record audio from the microphone and save it as a .wav file.
    Essential for building the voice biometrics dataset.
    """
    
    def __init__(self, folder_name="Records"):
        self.folder_name = folder_name
        os.makedirs(self.folder_name, exist_ok=True)

    def record_audio(self, filename, duration=2.0, fs=44100):
        """
        Records audio from the default microphone and saves it.
        fs = 44100 Hz is standard CD quality.
        """
        print(f"\n[SYSTEM] Get ready... Recording in 2 seconds...")
        time.sleep(2) # Time to prepare after pressing Enter
        
        print(f"[RECORDING] Capturing: {filename} for {duration} seconds...")
        
        # Capture the audio from the microphone
        recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype=np.int16)
        sd.wait() # Block execution until the recording finishes
        
        print("[RECORDING] Complete!")

        # Combine folder name and file name
        filepath = os.path.join(self.folder_name, filename)

        target_directory = os.path.dirname(filepath)
        os.makedirs(target_directory, exist_ok=True)

        # Save the recording as a .wav file
        wavfile.write(filepath, fs, recording)
        
        print(f"[SUCCESS] Saved successfully: {filepath}")
        return filepath

if __name__ == "__main__":
    recorder = AudioRecorder()
    
    # Record master password x times (for the enroll_user function)
    x = 8
    # Notice the new folder structure: we specify the keyword folder
    keyword = "test_keyword"
    for i in range(x):
        recorder.record_audio(f"MasterVoices/{keyword}/master_voice_{i+1}.wav", duration=3.0)
        
    # Record a test attempt (for the verify_user function)
    recorder.record_audio(f"attempt_today_{dt}.wav", duration=3.0)