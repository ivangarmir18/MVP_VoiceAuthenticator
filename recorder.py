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

    def passive_listen_and_record(self, filename, threshold=800, duration=2.5, fs=44100):
        """
        Implements a Voice Activity Detection (VAD) layer.
        Continuously monitors the microphone and triggers an instant recording
        only when the acoustic energy surpasses the defined threshold.
        """
        print(f"\n[VAD] System sleeping. Waiting for acoustic trigger (Threshold: {threshold})...")
        
        while True:
            # Capture a micro-chunk of audio (0.1 seconds) to analyze environmental noise
            chunk = sd.rec(int(0.1 * fs), samplerate=fs, channels=1, dtype=np.int16)
            sd.wait()
            
            peak_volume = np.max(np.abs(chunk))
            
            # If the noise crosses our sensitivity threshold, break the loop and wake up
            if peak_volume > threshold:
                print(f"[VAD] Acoustic spike detected! (Peak: {peak_volume:.0f}) Waking up...")
                break
                
        # INSTANT RECORDING
        print(f"[RECORDING] Instantly capturing: {filename} for {duration} seconds...")
        recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype=np.int16)
        sd.wait() 
        print("[RECORDING] Complete!")

        filepath = os.path.join(self.folder_name, filename)

        target_directory = os.path.dirname(filepath)
        os.makedirs(target_directory, exist_ok=True)

        wavfile.write(filepath, fs, recording)
        
        print(f"[SUCCESS] VAD capture saved successfully: {filepath}")
        return filepath


if __name__ == "__main__":
    recorder = AudioRecorder()
    
    # Record master password x times (for the enroll_user function)
    x = 8
    # Notice the new folder structure: we specify the keyword folder
    keyword = "test_keyword"
    
    # Example of normal recording
    # for i in range(x):
    #     recorder.record_audio(f"MasterVoices/{keyword}/master_voice_{i+1}.wav", duration=3.0)
        
    # Example of VAD recording (Try speaking into your mic when this runs!)
    print("\nTEST VAD MODE")
    recorder.passive_listen_and_record(f"vad_attempt_{dt}.wav", duration=2.5)