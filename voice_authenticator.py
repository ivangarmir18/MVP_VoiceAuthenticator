import librosa
import numpy as np
import datetime
import os

# Date string for file naming
dt = datetime.datetime.now().strftime("%d-%m-%Y")
dir_name = "Records"

class VoiceAuthenticator:
    """
    A Minimum Viable Product (MVP) class for Voice Biometrics and Keyword Spotting.
    Uses full MFCC matrices and Dynamic Time Warping (DTW) to handle timing variations.
    """
    
    def __init__(self):
        # A dictionary to hold multiple master matrices grouped by keyword
        self.reference_mfccs = {}

    def extract_full_mfcc(self, file_path):
        """
        Extracts Static MFCCs and Delta features to separate 
        speaker identity from phonetic content.
        """
        # Load the audio
        signal, sr = librosa.load(file_path, sr=None)
        
        # Extract static MFCCs (The "Who" - Vocal tract shape)
        mfccs = librosa.feature.mfcc(y=signal, sr=sr, n_mfcc=13)
        
        # Extract Delta MFCCs (The "What" - Velocity of phonetic change)
        deltas = librosa.feature.delta(mfccs)
        
        # Extract Delta-Delta MFCCs (Acceleration of phonetic change)
        deltas_2 = librosa.feature.delta(mfccs, order=2)
        
        # Concatenate everything into a single robust feature matrix (39 features per frame)
        combined_features = np.vstack([mfccs, deltas, deltas_2])
        
        # Z-Score Normalization to fix the volume variation issue
        features_normalized = (combined_features - np.mean(combined_features)) / np.std(combined_features)
        
        return features_normalized

    def enroll_user(self, master_folder="Records/MasterVoices"):
        """
        Scans the master folder, creating dictionary keys for each subfolder,
        and saves the master voice prints into the system.
        """
        print("\n[PHASE] ENROLLMENT...")
        if not os.path.exists(master_folder):
            print(f"[ERROR] Directory {master_folder} not found.")
            return

        # Iterate over the contents of the master_folder
        for keyword in os.listdir(master_folder):
            keyword_path = os.path.join(master_folder, keyword)
            
            if os.path.isdir(keyword_path):
                self.reference_mfccs[keyword] = [] # Initialize list for this keyword
                
                for filename in os.listdir(keyword_path):
                    if filename.endswith(".wav"):
                        filepath = os.path.join(keyword_path, filename)
                        mfcc = self.extract_full_mfcc(filepath)
                        self.reference_mfccs[keyword].append(mfcc)
                        
        print(f"[SUCCESS] User enrolled. Active keywords: {list(self.reference_mfccs.keys())}")
        
    def verify_user(self, test_path, threshold=70.0):
        """
        Compares a new audio file against ALL master prints in the dictionary using DTW.
        """
        print("\n[PHASE] VERIFICATION...")
        if not self.reference_mfccs:
            print("[ERROR] No user enrolled in the system.")
            return False
            
        test_mfcc = self.extract_full_mfcc(test_path)
        
        best_distance = float('inf')
        best_keyword = None
        
        # Iterate through both the keys (keywords) and values (mfcc lists) of our dictionary.
        for keyword, ref_list in self.reference_mfccs.items():
            for ref_mfcc in ref_list:
                # Compute the DTW distance between the reference and test MFCCs
                D, wp = librosa.sequence.dtw(X=ref_mfcc, Y=test_mfcc)
                
                # The total mathematical distance is the last element of the cost matrix
                current_distance = D[-1, -1]
                
                if current_distance < best_distance:
                    best_distance = current_distance
                    best_keyword = keyword
        
        print(f"[INFO] DTW Best Match: '{best_keyword}' with Distance: {best_distance:.2f}")
        
        # Decision Logic
        if best_distance < threshold:
            print(f"[AUTH] Access Granted: Identity and Keyword '{best_keyword}' Verified.")
            return True
        else:
            print("[AUTH] Access Denied: Impostor or wrong keyword detected.")
            return False

if __name__ == "__main__":
    # Initialize our system
    jarvis = VoiceAuthenticator()

    # Now we just pass the root folder; the function will scan the subfolders automatically
    jarvis.enroll_user("Records/MasterVoices")

    # Test it with today's attempt
    # jarvis.verify_user(f"Records/attempt_today_{dt}.wav")