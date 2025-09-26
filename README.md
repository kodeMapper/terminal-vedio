# Terminal Video Player (Farado) 🎬

A Python-based terminal video player that converts video files into ASCII art and plays them directly in your terminal with synchronized audio support.

## Features ✨

- 🎥 **ASCII Video Playback**: Converts video frames to ASCII art using brightness-based character mapping
- 🎵 **Synchronized Audio**: Plays audio alongside the ASCII video for a complete experience
- ⚙️ **Customizable Settings**: Adjustable terminal width and FPS settings
- 🔄 **Real-time Conversion**: Processes video frames on-the-fly for smooth playback
- 🎮 **Interactive Controls**: Keyboard interrupt support to stop playback
- 📁 **Built-in Audio**: Automatically uses `audio.mp3` from the project directory

## Requirements 📋

- Python 3.6+
- OpenCV (`cv2`)
- Pygame
- NumPy

## Installation 🚀

1. Clone this repository:
```bash
git clone https://github.com/kodeMapper/terminal-vedio.git
cd terminal-vedio
```

2. Install required dependencies:
```bash
pip install opencv-python pygame numpy
```

## Usage 💻

1. Run the script:
```bash
python index.py
```

2. Follow the interactive prompts:
   - Enter the path to your video file
   - Set terminal width (default: 80 characters)
   - Set FPS (default: uses original video FPS)

3. Enjoy your ASCII video with audio! Press `Ctrl+C` to stop playback.

## How It Works 🔧

The application works by:

1. **Frame Extraction**: Uses OpenCV to read video frames
2. **ASCII Conversion**: Converts each frame to grayscale and maps pixel brightness to ASCII characters
3. **Terminal Display**: Clears the terminal and prints ASCII frames in sequence
4. **Audio Sync**: Plays background audio using Pygame mixer with looping support
5. **Timing Control**: Maintains original video FPS or custom FPS for smooth playback

### ASCII Character Set
The conversion uses this brightness-to-character mapping:
```
" .:-=+*#%@"
```
Where spaces represent dark pixels and `@` represents bright pixels.

## File Structure 📁

```
farado/
├── index.py      # Main application script
├── audio.mp3     # Default audio file
├── vid.mp4       # Sample video file
└── README.md     # This file
```

## Configuration Options ⚙️

- **Terminal Width**: Controls the horizontal resolution of ASCII art (default: 80)
- **FPS**: Frame rate for playback (default: original video FPS)
- **Audio File**: Automatically uses `audio.mp3` from the script directory

## Supported Formats 📹

- **Video**: Any format supported by OpenCV (MP4, AVI, MOV, etc.)
- **Audio**: Any format supported by Pygame (MP3, WAV, OGG, etc.)

## Example Output 🎨

```
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@@%%########%%%%@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@%%#######*****####%%%%@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@@@@@@@@@@%%######*******++++**####%%@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@@@@@@@%%######******+++====++**####%%%@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
```

## Troubleshooting 🔧

**Video not found error:**
- Ensure the video file path is correct
- Check that the video format is supported by OpenCV

**Audio not playing:**
- Verify `audio.mp3` exists in the script directory
- Check that Pygame mixer is properly installed
- Ensure audio format is supported

**Performance issues:**
- Reduce terminal width for better performance
- Lower the FPS if playback is too fast/slow
- Close other applications to free up system resources

## Contributing 🤝

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License 📄

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments 🙏

- Built with OpenCV for video processing
- Pygame for audio playback
- Inspired by ASCII art and terminal-based media players

---

**Note**: This is a fun project demonstrating ASCII art video conversion. For best results, use videos with good contrast and consider your terminal's font size and color scheme.