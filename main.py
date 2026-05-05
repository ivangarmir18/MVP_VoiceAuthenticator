import os
import time
from recorder import AudioRecorder
from voice_authenticator import VoiceAuthenticator

def display_menu():
    """
    Renders the standard CLI menu for the Edge Biometrics System.
    """
    print("\n" + "="*50)
    print("[SYSTEM] EDGE BIOMETRICS & KEYWORD SPOTTING (MVP)")
    print("="*50)
    print(" 1. Enroll New Command (Requires 8 varied samples)")
    print(" 2. Run Authentication Test")
    print(" 3. Exit System")
    print("="*50)

def enroll_new_keyword(recorder):
    """
    Guides the user through a data augmentation pipeline to build 
    a robust template profile against acoustic variations.
    """
    raw_keyword = input("\n[INPUT] Enter the new keyword identifier: ")
    
    # Sanitize user input to ensure directory-safe keyword identifiers
    keyword = raw_keyword.strip().replace(" ", "_").lower()
    
    if not keyword:
        print("[ERROR] Invalid keyword identifier.")
        return

    # Acoustic conditions array for domain randomization
    conditions = [
        "Standard (15 cm from microphone)",
        "Distance variation (0.5 meters away)",
        "Distance variation (1.0 meter away)",
        "Temporal variation (Speak faster than usual)",
        "Temporal variation (Speak slower than usual)",
        "Pitch variation (Slightly deeper voice)",
        "Pitch variation (Slightly higher voice)",
        "Cover your mouth with your hand while speaking"
    ]

    print(f"\n[ENROLLMENT] Initializing calibration sequence for: '{keyword}'")
    print("[INFO] The system requires diverse samples to map acoustic variations.")
    input("[PROMPT] Press ENTER to begin sequence...")
    
    total_samples = len(conditions)
    
    for i in range(total_samples):
        print(f"\n--- Sample {i+1}/{total_samples} ---")
        print(f"REQUIREMENT: {conditions[i]}")
        
        # Construct the relative path for the new audio file
        file_path = os.path.join("MasterVoices", keyword, f"sample_{i+1}.wav")
        
        # Trigger the hardware recording interface
        recorder.record_audio(file_path, duration=2.5)
        time.sleep(1) # Hardware buffer delay
        
    print(f"\n[SUCCESS] Keyword '{keyword}' successfully calibrated and stored.")

def run_authentication(recorder, authenticator):
    """
    Executes the verification pipeline by recording a live attempt 
    and matching it against the enrolled database.
    """
    # Load the current state of the database into memory
    authenticator.enroll_user("Records/MasterVoices")
    
    print("\n[AUTH] System is ready. Waiting for acoustic input...")
    input("[PROMPT] Press ENTER, then speak your command...")
    
    # Capture the live attempt
    attempt_path = recorder.record_audio("current_attempt.wav", duration=2.5)
    
    # Execute the matching algorithm
    authenticator.verify_user(attempt_path, threshold=70.0)

def main():
    # Initialize hardware and biometric core instances
    sys_recorder = AudioRecorder()
    sys_authenticator = VoiceAuthenticator()
    
    while True:
        display_menu()
        choice = input("[INPUT] Select an operation (1/2/3): ")

        if choice == "1":
            enroll_new_keyword(sys_recorder)
        elif choice == "2":
            run_authentication(sys_recorder, sys_authenticator)
        elif choice == "3":
            print("[SYSTEM] Shutting down...")
            break
        else:
            print("[ERROR] Invalid selection. Please try again.")

if __name__ == "__main__":
    main()