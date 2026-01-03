import cv2
import os
import time
import numpy as np
import pygame
import threading
import sys
import shutil

def convert_frame_to_ascii(frame, width=80):
    """
    Convert a frame to ASCII art using a character set based on brightness
    """

    ascii_chars = " .:-=+*#%@"
    
    height = int(frame.shape[0] * width / frame.shape[1] / 2) 
    if height == 0:
        height = 1
        
    resized_frame = cv2.resize(frame, (width, height))

    if len(resized_frame.shape) > 2:
        gray_frame = cv2.cvtColor(resized_frame, cv2.COLOR_BGR2GRAY)
    else:
        gray_frame = resized_frame
    
    normalized = gray_frame / 255.0
    ascii_frame = ""
    
    for row in normalized:
        for pixel in row:
            index = int(pixel * (len(ascii_chars) - 1)) 
            ascii_frame += ascii_chars[index]
        ascii_frame += "\n"
    
    return ascii_frame

def play_audio(audio_path):
    """
    Play audio file in the background with looping
    """
    try:
        pygame.mixer.init()
        pygame.mixer.music.load(audio_path)
        pygame.mixer.music.play(-1)  # -1 means loop indefinitely
    except pygame.error as e:
        print(f"Error playing audio: {e}")

def play_video_in_terminal(video_path, width=None, fps=30, audio_path=None):
    """
    Play a video in the terminal using ASCII characters with optional audio
    """
    if not os.path.exists(video_path):
        print(f"Error: Video file '{video_path}' not found.")
        return
    
    # Start audio playback in a separate thread if audio file is provided
    if audio_path and os.path.exists(audio_path):
        audio_thread = threading.Thread(target=play_audio, args=(audio_path,))
        audio_thread.daemon = True
        audio_thread.start()
        print(f"Playing audio: {audio_path}")
    elif audio_path:
        print(f"Warning: Audio file '{audio_path}' not found.")
    
    cap = cv2.VideoCapture(video_path)

    if width is None:
        terminal_width, terminal_height = shutil.get_terminal_size()
        video_width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
        video_height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
        
        if video_width > 0 and video_height > 0:
            aspect_ratio = video_height / video_width
            # Calculate max width based on terminal height (considering 0.5 char aspect ratio)
            # h = w * aspect_ratio * 0.5  =>  w = h / (aspect_ratio * 0.5)
            max_width_by_height = (terminal_height - 1) / (aspect_ratio * 0.5)
            width = int(min(terminal_width, max_width_by_height))
        else:
            width = 80

    video_fps = cap.get(cv2.CAP_PROP_FPS)
    frame_delay = 1.0 / video_fps if video_fps > 0 else 1.0 / fps
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            ascii_art = convert_frame_to_ascii(frame, width)
            
            os.system('cls' if os.name == 'nt' else 'clear')
            print(ascii_art)
            
            time.sleep(frame_delay)
            
    except KeyboardInterrupt:
        print("\nVideo playback interrupted.")
    
    finally:
        cap.release()
        # Stop audio when video ends
        if audio_path:
            pygame.mixer.music.stop()
            pygame.mixer.quit()

if __name__ == "__main__":

    if len(sys.argv) > 1:
        video_path = sys.argv[1]
    else:
        video_path = input("Enter the path to the video file: ").strip()
    
    if len(sys.argv) > 2:
        try:
            width = int(sys.argv[2])
        except ValueError:
            width = None
    else:
        try:
            user_input = input("Enter terminal width (default: auto-fit): ")
            width = int(user_input) if user_input else None
        except ValueError:
            width = None

    if len(sys.argv) > 3:
        try:
            fps = int(sys.argv[3])
        except ValueError:
            fps = 0
    else:
        try:
            fps = int(input("Enter FPS (default: use video FPS): ") or "0")
        except ValueError:
            fps = 0
    
    # Use the audio.mp3 file in the same directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    audio_path = os.path.join(script_dir, "audio.mp3")
    
    play_video_in_terminal(video_path, width, fps, audio_path)