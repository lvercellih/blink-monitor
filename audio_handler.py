import platform
import os
import subprocess
import threading

def _play_beep():
    system = platform.system()
    try:
        if system == "Windows":
            import winsound
            winsound.Beep(1000, 200)  # 1000Hz for 200ms
        elif system == "Darwin":  # macOS
            # Use the built-in system sound
            subprocess.run(["afplay", "/System/Library/Sounds/Tink.aiff"], check=False)
        else:  # Linux and others
            # Try the system bell first
            print('\a', end='', flush=True)
            # Fallback to common Linux sound players if available
            # This is a best-effort for Linux
            subprocess.run(["paplay", "/usr/share/sounds/freedesktop/stereo/message.oga"], check=False)
    except Exception:
        # If all else fails, at least we printed the bell character
        pass

def beep():
    """Triggers a beep in a separate thread to avoid blocking the main loop."""
    threading.Thread(target=_play_beep, daemon=True).start()

if __name__ == "__main__":
    print("Testing beep...")
    beep()
