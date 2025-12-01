#!/usr/bin/env python3
"""
YouTube Audio Downloader
Downloads audio track from YouTube videos in MP3 format
"""

import sys
import os
import re
from pathlib import Path


def load_settings():
    """
    Load settings from settings.md file

    Returns:
        dict: Settings dictionary with destination_dir
    """
    settings = {'destination_dir': 'downloads'}  # default
    settings_file = Path(__file__).parent / 'settings.md'

    if settings_file.exists():
        try:
            with open(settings_file, 'r') as f:
                content = f.read()
                # Parse destination_dir setting
                match = re.search(r'destination_dir\s*=\s*["\']([^"\']+)["\']', content)
                if match:
                    dest_dir = match.group(1)
                    # Expand ~ to home directory
                    settings['destination_dir'] = os.path.expanduser(dest_dir)
        except Exception as e:
            print(f"Warning: Could not read settings.md: {e}")
            print("Using default download directory: downloads")

    return settings


def download_audio(url, output_dir=None):
    """
    Download audio from a YouTube video

    Args:
        url: YouTube video URL
        output_dir: Directory to save the downloaded audio (if None, uses 'downloads')
    """
    try:
        import yt_dlp
    except ImportError:
        print("Error: yt-dlp is not installed.")
        print("Install it with: pip install yt-dlp")
        sys.exit(1)

    # Use default if not specified
    if output_dir is None:
        output_dir = 'downloads'

    # Create output directory if it doesn't exist
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    # Configure yt-dlp options
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [
            {
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            },
            {
                'key': 'EmbedThumbnail',
                'already_have_thumbnail': False,
            },
        ],
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
        'writethumbnail': True,
        'quiet': False,
        'no_warnings': False,
    }

    print(f"Downloading audio from: {url}")
    print(f"Output directory: {output_dir}\n")

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            # Replace extension with mp3
            filename = os.path.splitext(filename)[0] + '.mp3'
            print(f"\nDownload complete!")
            print(f"Saved to: {filename}")
            return filename
    except Exception as e:
        print(f"Error downloading audio: {e}")
        sys.exit(1)


def print_help():
    """Print help message"""
    help_text = """
YouTube Audio Downloader

USAGE:
  python youtube_mpeg_download.py "URL" [output_directory]

IMPORTANT - URL QUOTING:
  You MUST put the YouTube URL in quotes (speech marks) when using zsh:

  ✓ Correct:   python youtube_mpeg_download.py "https://www.youtube.com/watch?v=VIDEO_ID"
  ✗ Wrong:     python youtube_mpeg_download.py https://www.youtube.com/watch?v=VIDEO_ID

  The quotes are required because zsh treats ? and & as special characters.

EXAMPLES:
  # Download to default directory (set in settings.md)
  python youtube_mpeg_download.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

  # Download to custom directory
  python youtube_mpeg_download.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" my_music

CONFIGURATION:
  Edit settings.md to set your default download directory:
    destination_dir = "~/Music/Brians Music"

FEATURES:
  - Downloads highest quality audio available
  - Converts to MP3 format (192kbps)
  - Automatically embeds YouTube thumbnail as album art
  - Preserves original video title as filename

OPTIONS:
  -h, --help    Show this help message
"""
    print(help_text)


def main():
    """Main function to handle command line arguments"""
    # Check for help flag
    if len(sys.argv) > 1 and sys.argv[1] in ['-h', '--help']:
        print_help()
        sys.exit(0)

    if len(sys.argv) < 2:
        print_help()
        sys.exit(1)

    # Load settings
    settings = load_settings()

    # Reconstruct URL from arguments (handles unquoted URLs split by shell)
    # If there are multiple args and they look like URL parts, join them
    args = sys.argv[1:]

    # Check if last arg is a directory path (doesn't start with http or contain = or &)
    output_dir = None
    if len(args) > 1 and not args[-1].startswith('http') and '=' not in args[-1] and '&' not in args[-1]:
        output_dir = args[-1]
        url_parts = args[:-1]
    else:
        url_parts = args

    # Join URL parts with '?' for the query string
    if len(url_parts) > 1:
        url = url_parts[0] + '?' + ''.join(url_parts[1:])
    else:
        url = url_parts[0]

    # Use settings if no output dir specified
    if output_dir is None:
        output_dir = settings['destination_dir']

    download_audio(url, output_dir)


if __name__ == '__main__':
    main()
