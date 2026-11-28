#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YouTube Video Downloader
Supports downloading regular YouTube videos and Shorts
"""

import os
import sys
from pathlib import Path
import yt_dlp

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')


class YouTubeDownloader:
    def __init__(self, output_dir="downloads"):
        """
        Initialize the YouTube downloader
        
        Args:
            output_dir: Directory where videos will be saved
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
    def download(self, url, quality="best", format_type="mp4"):
        """
        Download a YouTube video or Short
        
        Args:
            url: YouTube video or Short URL
            quality: Video quality (best, 1080p, 720p, 480p, 360p, worst)
            format_type: Output format (mp4, webm, mkv)
        
        Returns:
            bool: True if download successful, False otherwise
        """
        try:
            # Configure download options
            ydl_opts = {
                'format': self._get_format_string(quality),
                'outtmpl': str(self.output_dir / '%(title)s.%(ext)s'),
                'merge_output_format': format_type,
                'progress_hooks': [self._progress_hook],
            }
            
            # Download the video
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                print(f"\n[+] Downloading from: {url}")
                info = ydl.extract_info(url, download=True)
                
                # Check if it's a Short
                is_short = self._is_short(info)
                video_type = "Short" if is_short else "Video"
                
                print(f"\n[SUCCESS] {video_type} downloaded successfully!")
                print(f"[FILE] Saved to: {self.output_dir / info['title']}.{format_type}")
                return True
                
        except Exception as e:
            print(f"\n[ERROR] Error downloading video: {str(e)}")
            return False
    
    def download_audio_only(self, url):
        """
        Download only the audio from a YouTube video or Short
        
        Args:
            url: YouTube video or Short URL
        
        Returns:
            bool: True if download successful, False otherwise
        """
        try:
            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': str(self.output_dir / '%(title)s.%(ext)s'),
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'progress_hooks': [self._progress_hook],
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                print(f"\n[AUDIO] Downloading audio from: {url}")
                info = ydl.extract_info(url, download=True)
                print(f"\n[SUCCESS] Audio downloaded successfully!")
                print(f"[FILE] Saved to: {self.output_dir / info['title']}.mp3")
                return True
                
        except Exception as e:
            print(f"\n[ERROR] Error downloading audio: {str(e)}")
            return False
    
    def get_video_info(self, url):
        """
        Get information about a YouTube video or Short without downloading
        
        Args:
            url: YouTube video or Short URL
        
        Returns:
            dict: Video information
        """
        try:
            ydl_opts = {'quiet': True}
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                is_short = self._is_short(info)
                
                return {
                    'title': info.get('title'),
                    'duration': info.get('duration'),
                    'uploader': info.get('uploader'),
                    'views': info.get('view_count'),
                    'type': 'Short' if is_short else 'Video',
                    'url': url
                }
        except Exception as e:
            print(f"[ERROR] Error getting video info: {str(e)}")
            return None
    
    def _get_format_string(self, quality):
        """Convert quality setting to yt-dlp format string"""
        quality_map = {
            'best': 'bestvideo+bestaudio/best',
            '1080p': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
            '720p': 'bestvideo[height<=720]+bestaudio/best[height<=720]',
            '480p': 'bestvideo[height<=480]+bestaudio/best[height<=480]',
            '360p': 'bestvideo[height<=360]+bestaudio/best[height<=360]',
            'worst': 'worstvideo+worstaudio/worst'
        }
        return quality_map.get(quality, quality_map['best'])
    
    def _is_short(self, info):
        """
        Determine if the video is a YouTube Short
        
        Args:
            info: Video information dictionary from yt-dlp
        
        Returns:
            bool: True if it's a Short, False otherwise
        """
        # Check if duration is 60 seconds or less (typical for Shorts)
        duration = info.get('duration', 0)
        
        # Check if URL contains 'shorts'
        url = info.get('webpage_url', '')
        
        return duration <= 60 or '/shorts/' in url
    
    def _progress_hook(self, d):
        """Display download progress"""
        if d['status'] == 'downloading':
            percent = d.get('_percent_str', 'N/A')
            speed = d.get('_speed_str', 'N/A')
            eta = d.get('_eta_str', 'N/A')
            print(f"\r[PROGRESS] {percent} | Speed: {speed} | ETA: {eta}", end='')
        elif d['status'] == 'finished':
            print("\n[PROCESSING] Converting...")


def main():
    """Main function for command-line usage"""
    print("=" * 60)
    print("YouTube Video & Shorts Downloader")
    print("=" * 60)
    
    # Create downloader instance
    downloader = YouTubeDownloader()
    
    if len(sys.argv) > 1:
        # Use command-line argument
        url = sys.argv[1]
        quality = sys.argv[2] if len(sys.argv) > 2 else "best"
        
        # Check if audio-only flag is present
        if '--audio' in sys.argv:
            downloader.download_audio_only(url)
        else:
            downloader.download(url, quality=quality)
    else:
        # Interactive mode
        while True:
            print("\nOptions:")
            print("1. Download video")
            print("2. Download audio only")
            print("3. Get video info")
            print("4. Exit")
            
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '4':
                print("Goodbye!")
                break
            
            url = input("Enter YouTube URL (video or Short): ").strip()
            
            if not url:
                print("[ERROR] URL cannot be empty!")
                continue
            
            if choice == '1':
                print("\nQuality options: best, 1080p, 720p, 480p, 360p, worst")
                quality = input("Enter quality (press Enter for 'best'): ").strip() or 'best'
                downloader.download(url, quality=quality)
                
            elif choice == '2':
                downloader.download_audio_only(url)
                
            elif choice == '3':
                info = downloader.get_video_info(url)
                if info:
                    print("\n" + "=" * 60)
                    print(f"Title: {info['title']}")
                    print(f"Type: {info['type']}")
                    print(f"Uploader: {info['uploader']}")
                    print(f"Duration: {info['duration']} seconds")
                    print(f"Views: {info['views']:,}")
                    print("=" * 60)
            else:
                print("[ERROR] Invalid choice!")


if __name__ == "__main__":
    main()
