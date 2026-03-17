import cv2
import time
import sys
import os
from detector import BlinkDetector
from audio_handler import beep

def main():
    # Configuration
    SESSION_DURATION = 60  # seconds
    NO_BLINK_THRESHOLD = 10  # seconds
    BLINK_RATIO_THRESHOLD = 0.75  # 75% of baseline EAR
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    detector = BlinkDetector()
    
    blink_count = 0
    start_time = None
    last_blink_time = time.time()
    last_beep_time = 0
    is_blinking = False
    
    print("\n" + "="*30)
    print("   BLINK MONITOR STARTING")
    print("="*30)
    print("Step 1: Calibration (Look at the camera naturally)")
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            current_time = time.time()
            ear, landmarks = detector.process_frame(frame)
            
            # --- Logic ---
            status_text = "Scanning..."
            if ear is not None:
                if not detector.is_calibrated:
                    if detector.calibrate(ear):
                        print("Step 2: Monitoring Started (Duration: 1 min)")
                        start_time = time.time()
                        last_blink_time = time.time()
                    status_text = "Calibrating..."
                else:
                    # Blink Detection
                    if ear < (detector.baseline_ear * BLINK_RATIO_THRESHOLD):
                        if not is_blinking:
                            blink_count += 1
                            is_blinking = True
                            last_blink_time = current_time
                    else:
                        is_blinking = False
                    
                    # Reminder Logic
                    seconds_since_blink = current_time - last_blink_time
                    if seconds_since_blink > NO_BLINK_THRESHOLD:
                        if current_time - last_beep_time > 2: # Beep every 2s max
                            beep()
                            last_beep_time = current_time
                    
                    status_text = f"Blinks: {blink_count}"
                    
                    # Check Session End
                    elapsed = current_time - start_time
                    if elapsed >= SESSION_DURATION:
                        break

            # --- CLI Dashboard (Overwriting line) ---
            if start_time:
                elapsed = time.time() - start_time
                bpm = (blink_count / elapsed) * 60 if elapsed > 0 else 0
                since_blink = time.time() - last_blink_time
                sys.stdout.write(f"\rTime: {int(elapsed)}s | Blinks: {blink_count} | BPM: {bpm:.1f} | Last Blink: {since_blink:.1f}s    ")
                sys.stdout.flush()

            # --- Visual Overlay ---
            # Draw landmarks for visual feedback
            if landmarks:
                h, w, _ = frame.shape
                # Just draw eye points for clarity
                for idx in detector.LEFT_EYE + detector.RIGHT_EYE:
                    pt = landmarks[idx]
                    cv2.circle(frame, (int(pt.x * w), int(pt.y * h)), 2, (0, 255, 0), -1)
            
            cv2.putText(frame, status_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.imshow("Blink Monitor (Press 'q' to quit)", frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except KeyboardInterrupt:
        pass
    finally:
        cap.release()
        cv2.destroyAllWindows()
        
        # --- Final Summary ---
        if start_time:
            final_elapsed = time.time() - start_time
            final_bpm = (blink_count / final_elapsed) * 60 if final_elapsed > 0 else 0
            print("\n\n" + "="*30)
            print("       SESSION SUMMARY")
            print("="*30)
            print(f"Total Time:   {final_elapsed:.1f} seconds")
            print(f"Total Blinks: {blink_count}")
            print(f"Average BPM:  {final_bpm:.1f}")
            print("="*30 + "\n")

if __name__ == "__main__":
    main()
