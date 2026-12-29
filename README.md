# LyricsPlayer

A small Python project built out of love for **"Like a Stone" by Audioslave**.

LyricsPlayer started as a personal project to create a synchronized lyrics experience for a song I genuinely love, while learning Python along the way.

For now, it's designed specifically for *Like a Stone*. Support for other songs is a possibility for the future, but there's no guarantee or fixed roadmap. The main goal is to enjoy the process of building something personal while improving my programming skills.

## Features

- Audio playback using Pygame.
- Manually synchronized lyrics.
- Timestamp-based lyric display.
- Custom lyric timing recorder.
- Experimental visual interface with an animated campfire background.
- Planned: animated text, distressed typography, and potentially support for other songs.

## Built With

- Python
- Pygame CE
- OpenCV
- Keyboard

## Project Structure

```text
LyricsPlayer/
├── recorder.py
├── player.py
├── lyrics.txt
├── timed_lyrics.txt
├── like_a_stone.mp3
├── ui.py
├── campfire.mp4
├── .gitignore
└── README.md
```

## Getting Started

### Requirements

- Python 3
- pip

### Installation

Install the required packages:

```bash
python -m pip install pygame-ce opencv-python keyboard
```

### Usage

1. Place the song audio file in the project folder.
2. Keep the lyrics in `lyrics.txt`, one line per row.
3. Run the recorder:

```bash
python recorder.py
```

4. Follow the prompts to synchronize each lyric line.
5. Run the player:

```bash
python player.py
```

## Current Status

**In Development**

The basic audio playback and lyric synchronization are working. The visual interface is experimental and still being developed.

## License

Personal project. License to be determined.
