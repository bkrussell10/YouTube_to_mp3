# YouTube Audio Downloader

Download audio tracks from YouTube videos in MP3 format.

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Install FFmpeg (required for audio conversion):
   - **macOS**: `brew install ffmpeg`
   - **Ubuntu/Debian**: `sudo apt install ffmpeg`
   - **Windows**: Download from https://ffmpeg.org/download.html

## Configuration

Edit `settings.md` to set your default download directory:
```
destination_dir = "~/Music/Brians Music"
```

## Usage

For detailed help:
```bash
python youtube_mpeg_download.py --help
```

Basic usage (quotes required in zsh):
```bash
python youtube_mpeg_download.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

**IMPORTANT:** You MUST use quotes around the URL in zsh because `?` and `&` are special characters.

Specify custom output directory:
```bash
python youtube_mpeg_download.py "https://www.youtube.com/watch?v=VIDEO_ID" my_music
```

### Examples

Download using settings.md directory:
```bash
python youtube_mpeg_download.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

Download to custom folder:
```bash
python youtube_mpeg_download.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" my_music
```

## Features

- Downloads highest quality audio available
- Converts to MP3 format (192kbps)
- **Automatically downloads and embeds YouTube thumbnail as album art**
- Preserves original video title as filename
- Creates output directory automatically if it doesn't exist
