import argparse
import os
from pathlib import Path
import yt_dlp

def main():
    parser = argparse.ArgumentParser(description="Download video using yt-dlp")
    parser.add_argument("--url", required=True, help="URL of the video to download")
    parser.add_argument("--output-dir", help="Directory to save the video", default=None)
    
    args = parser.parse_args()
    
    # improved default: ./downloads relative to skill root
    if args.output_dir:
        output_path = Path(args.output_dir)
    else:
        # Default to ~/Downloads/yt-dlp if possible, otherwise ./downloads
        home_downloads = Path.home() / "Downloads"
        if home_downloads.exists():
            output_path = home_downloads
        else:
            output_path = Path(__file__).parent.parent / "downloads"
    
    output_path.mkdir(parents=True, exist_ok=True)
    
    print(f"Downloading to: {output_path}")
    
    ydl_opts = {
        'outtmpl': str(output_path / '%(title)s.%(ext)s'),
        'format': 'bestvideo+bestaudio/best',
        'merge_output_format': 'mp4',
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([args.url])
        print("Download completed successfully!")
    except Exception as e:
        print(f"Error downloading video: {e}")
        exit(1)

if __name__ == "__main__":
    main()
