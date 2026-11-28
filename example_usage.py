#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Example usage of the YouTube Downloader
"""

from youtube_downloader import YouTubeDownloader

def main():
    # Create a downloader instance
    downloader = YouTubeDownloader(output_dir="downloads")
    
    # Example 1: Download a regular YouTube video
    print("Example 1: Downloading a regular video...")
    # downloader.download("https://www.youtube.com/watch?v=dQw4w9WgXcQ", quality="720p")
    
    # Example 2: Download a YouTube Short
    print("\nExample 2: Downloading a YouTube Short...")
    # downloader.download("https://www.youtube.com/shorts/EXAMPLE_SHORT_ID")
    
    # Example 3: Download audio only
    print("\nExample 3: Downloading audio only...")
    # downloader.download_audio_only("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
    
    # Example 4: Get video information without downloading
    print("\nExample 4: Getting video information...")
    # info = downloader.get_video_info("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
    # if info:
    #     print(f"Title: {info['title']}")
    #     print(f"Type: {info['type']}")
    #     print(f"Duration: {info['duration']} seconds")
    #     print(f"Views: {info['views']:,}")
    
    print("\nUncomment the lines above to test the downloader!")
    print("Replace example URLs with actual YouTube URLs you want to download.")

if __name__ == "__main__":
    main()
