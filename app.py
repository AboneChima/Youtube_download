#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Universal Video Downloader - Flask Backend
Supports YouTube, TikTok, Instagram, Snapchat, and 1000+ platforms
Version: 1.0.1
"""

import os
import sys
import json
import shutil
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import yt_dlp
import threading
import uuid
import time
from snapchat_handler import SnapchatDownloader

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

app = Flask(__name__)
CORS(app)

DOWNLOAD_FOLDER = Path("downloads")
DOWNLOAD_FOLDER.mkdir(exist_ok=True)

# Check for ffmpeg at startup
print("[DEBUG] Checking for ffmpeg...", flush=True)
ffmpeg_path = shutil.which('ffmpeg')
if ffmpeg_path:
    print(f"[DEBUG] ffmpeg found at: {ffmpeg_path}", flush=True)
else:
    print("[WARNING] ffmpeg not found in PATH!", flush=True)

ffprobe_path = shutil.which('ffprobe')
if ffprobe_path:
    print(f"[DEBUG] ffprobe found at: {ffprobe_path}", flush=True)
else:
    print("[WARNING] ffprobe not found in PATH!", flush=True)

# Initialize Snapchat handler
snapchat_downloader = SnapchatDownloader()

# Store download progress
download_progress = {}

class DownloadManager:
    @staticmethod
    def get_video_info(url):
        """Get video information without downloading"""
        try:
            ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'extract_flat': False,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                # Detect platform
                platform = DownloadManager.detect_platform(url)
                
                return {
                    'success': True,
                    'title': info.get('title', 'Unknown'),
                    'duration': info.get('duration', 0),
                    'thumbnail': info.get('thumbnail', ''),
                    'uploader': info.get('uploader', 'Unknown'),
                    'platform': platform,
                    'formats_available': DownloadManager.get_available_formats(info),
                    'url': url  # Store URL for later use
                }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def detect_platform(url):
        """Detect which platform the URL is from"""
        url_lower = url.lower()
        
        if 'youtube.com' in url_lower or 'youtu.be' in url_lower:
            return 'YouTube'
        elif 'tiktok.com' in url_lower:
            return 'TikTok'
        elif 'instagram.com' in url_lower:
            return 'Instagram'
        elif 'snapchat.com' in url_lower:
            return 'Snapchat'
        elif 'twitter.com' in url_lower or 'x.com' in url_lower:
            return 'Twitter/X'
        elif 'facebook.com' in url_lower or 'fb.watch' in url_lower:
            return 'Facebook'
        elif 'vimeo.com' in url_lower:
            return 'Vimeo'
        elif 'reddit.com' in url_lower:
            return 'Reddit'
        else:
            return 'Unknown'
    
    @staticmethod
    def get_available_formats(info):
        """Get list of available video formats from the actual video"""
        formats = []
        seen_qualities = set()
        
        # Get all available formats from the video
        if info.get('formats'):
            for f in info['formats']:
                # Only include formats with both video and audio or video only
                if f.get('vcodec') != 'none':
                    height = f.get('height')
                    if height and height not in seen_qualities and height >= 360:
                        seen_qualities.add(height)
                        
            # Sort and create quality options from available heights
            for height in sorted(seen_qualities, reverse=True):
                formats.append({
                    'quality': f"{height}p",
                    'type': 'video',
                    'available': True
                })
        
        # Always add audio option
        formats.append({'quality': 'Audio Only', 'type': 'audio', 'available': True})
        
        return formats
    
    @staticmethod
    def download_video(url, quality='best', format_type='video', download_id=None):
        """Download video with progress tracking"""
        try:
            print(f"[DEBUG] Starting download - ID: {download_id}, URL: {url}, Quality: {quality}, Type: {format_type}", flush=True)
            
            if download_id:
                download_progress[download_id] = {
                    'status': 'downloading',
                    'progress': 0,
                    'speed': 'N/A',
                    'eta': 'N/A'
                }
                print(f"[DEBUG] Initialized progress dict for {download_id}", flush=True)
            
            def progress_hook(d):
                if download_id and d['status'] == 'downloading':
                    # Clean ANSI escape codes from progress string
                    import re
                    percent_str = d.get('_percent_str', '0%')
                    # Remove ANSI color codes
                    percent_str = re.sub(r'\x1b\[[0-9;]*m', '', percent_str)
                    # Extract percentage
                    try:
                        progress = float(percent_str.strip().replace('%', ''))
                    except:
                        progress = 0
                    
                    download_progress[download_id].update({
                        'status': 'downloading',
                        'progress': progress,
                        'speed': d.get('_speed_str', 'N/A'),
                        'eta': d.get('_eta_str', 'N/A')
                    })
                elif download_id and d['status'] == 'finished':
                    download_progress[download_id].update({
                        'status': 'processing',
                        'progress': 95
                    })
            
            # Configure download options
            if format_type == 'audio':
                ydl_opts = {
                    'format': 'bestaudio/best',
                    'outtmpl': str(DOWNLOAD_FOLDER / '%(title)s.%(ext)s'),
                    'postprocessors': [{
                        'key': 'FFmpegExtractAudio',
                        'preferredcodec': 'mp3',
                        'preferredquality': '128',  # Lower quality = faster conversion
                    }],
                    'progress_hooks': [progress_hook],
                    'quiet': True,
                    'no_warnings': True,
                    'no_color': True,
                    'prefer_ffmpeg': True,
                    'keepvideo': False,
                }
                
                # Set ffmpeg location if found
                ffmpeg_path = shutil.which('ffmpeg')
                if ffmpeg_path:
                    # Get the directory containing ffmpeg
                    ffmpeg_dir = str(Path(ffmpeg_path).parent)
                    print(f"[DEBUG] Setting ffmpeg_location to: {ffmpeg_dir}", flush=True)
                    ydl_opts['ffmpeg_location'] = ffmpeg_dir
                else:
                    print("[WARNING] ffmpeg not found, conversion may fail", flush=True)
            else:
                # Parse quality - handle "Best", "best", or numeric values like "720p"
                quality_lower = str(quality).lower()
                
                if quality_lower == 'best' or not quality:
                    # Best quality available
                    format_str = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
                else:
                    # Extract numeric height from quality (e.g., "1080p" -> "1080", "720" -> "720")
                    import re
                    height_match = re.search(r'(\d+)', str(quality))
                    if height_match:
                        height = height_match.group(1)
                        format_str = f'bestvideo[height<={height}][ext=mp4]+bestaudio[ext=m4a]/bestvideo[height<={height}]+bestaudio/best[height<={height}]'
                    else:
                        # Fallback to best if we can't parse the quality
                        format_str = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
                
                ydl_opts = {
                    'format': format_str,
                    'outtmpl': str(DOWNLOAD_FOLDER / '%(title)s.%(ext)s'),
                    'merge_output_format': 'mp4',
                    'postprocessors': [{
                        'key': 'FFmpegVideoConvertor',
                        'preferedformat': 'mp4',
                    }],
                    'progress_hooks': [progress_hook],
                    'quiet': True,
                    'no_warnings': True,
                    'no_color': True,
                }
            
            # Download
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                
                # Find the downloaded file - check what was actually saved
                downloaded_file = None
                title = info['title']
                
                # For audio, yt-dlp creates .mp3 after conversion
                if format_type == 'audio':
                    # Look for files that start with the title
                    for file in DOWNLOAD_FOLDER.glob('*.mp3'):
                        if file.stem.startswith(title[:20]) or title[:20] in file.stem:
                            downloaded_file = file
                            break
                    
                    # If not found, try exact match
                    if not downloaded_file:
                        test_path = DOWNLOAD_FOLDER / f"{title}.mp3"
                        if test_path.exists():
                            downloaded_file = test_path
                else:
                    # For video
                    for ext in ['.mp4', '.mkv', '.webm']:
                        test_path = DOWNLOAD_FOLDER / f"{title}{ext}"
                        if test_path.exists():
                            downloaded_file = test_path
                            break
                
                # If still not found, get the most recent file
                if not downloaded_file:
                    files = list(DOWNLOAD_FOLDER.glob('*.*'))
                    if files:
                        downloaded_file = max(files, key=lambda x: x.stat().st_mtime)
                
                if downloaded_file and downloaded_file.exists():
                    filename = downloaded_file.name
                    filepath = str(downloaded_file)
                    
                    if download_id:
                        download_progress[download_id] = {
                            'status': 'completed',
                            'progress': 100,
                            'filename': filename,
                            'filepath': filepath
                        }
                    
                    return {
                        'success': True,
                        'filename': filename,
                        'filepath': filepath,
                        'title': info['title']
                    }
                else:
                    raise Exception("Downloaded file not found")
                
        except Exception as e:
            error_msg = str(e)
            print(f"[ERROR] Download failed for ID {download_id}: {error_msg}", flush=True)
            if download_id:
                download_progress[download_id] = {
                    'status': 'error',
                    'error': error_msg,
                    'progress': 0
                }
            return {
                'success': False,
                'error': error_msg
            }


@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/health')
def health():
    """Health check endpoint for Railway"""
    return jsonify({'status': 'ok', 'message': 'Server is running'}), 200

@app.route('/snapchat')
def snapchat():
    """Serve the Snapchat download page"""
    return render_template('snapchat.html')

@app.route('/api/info', methods=['POST'])
def get_info():
    """Get video information"""
    data = request.get_json()
    url = data.get('url')
    
    if not url:
        return jsonify({'success': False, 'error': 'No URL provided'})
    
    # Check if it's Snapchat content
    if 'snapchat' in url.lower() or '@' in url or (url and not url.startswith('http')):
        snap_result = snapchat_downloader.download(url)
        
        if snap_result.get('success'):
            if snap_result.get('use_ytdlp'):
                # It's a Spotlight, use regular yt-dlp
                info = DownloadManager.get_video_info(snap_result['url'])
                return jsonify(info)
            elif snap_result.get('stories'):
                # Multiple stories found
                return jsonify({
                    'success': True,
                    'type': 'snapchat_stories',
                    'username': snap_result.get('username'),
                    'stories': snap_result['stories'],
                    'platform': 'Snapchat',
                    'title': f"Stories from {snap_result.get('username')}",
                    'count': len(snap_result['stories'])
                })
            elif snap_result.get('url'):
                # Single story
                return jsonify({
                    'success': True,
                    'type': 'snapchat_story',
                    'url': snap_result['url'],
                    'title': snap_result.get('title', 'Snapchat Story'),
                    'thumbnail': snap_result.get('thumbnail', ''),
                    'platform': 'Snapchat',
                    'formats_available': [{'quality': 'Best', 'type': 'video', 'available': True}]
                })
        else:
            return jsonify(snap_result)
    
    info = DownloadManager.get_video_info(url)
    return jsonify(info)

@app.route('/api/download', methods=['POST'])
def download():
    """Start a download"""
    data = request.get_json()
    url = data.get('url')
    quality = data.get('quality', 'best')
    format_type = data.get('format_type', 'video')
    
    if not url:
        return jsonify({'success': False, 'error': 'No URL provided'})
    
    # Generate download ID
    download_id = str(uuid.uuid4())
    
    # Initialize progress immediately
    download_progress[download_id] = {
        'status': 'starting',
        'progress': 0,
        'speed': 'N/A',
        'eta': 'N/A'
    }
    
    # Start download in background thread
    def download_thread():
        try:
            DownloadManager.download_video(url, quality, format_type, download_id)
        except Exception as e:
            print(f"Download thread error: {e}")
            download_progress[download_id] = {
                'status': 'error',
                'error': str(e)
            }
    
    thread = threading.Thread(target=download_thread)
    thread.daemon = True
    thread.start()
    
    return jsonify({
        'success': True,
        'download_id': download_id
    })

@app.route('/api/progress/<download_id>')
def get_progress(download_id):
    """Get download progress"""
    progress = download_progress.get(download_id, {'status': 'not_found'})
    return jsonify(progress)

@app.route('/api/download-file/<path:filename>')
def download_file(filename):
    """Download the completed file"""
    try:
        # Decode URL-encoded filename
        from urllib.parse import unquote
        decoded_filename = unquote(filename)
        
        print(f"[DEBUG] Requested filename: {decoded_filename}", flush=True)
        
        filepath = DOWNLOAD_FOLDER / decoded_filename
        
        # If exact match doesn't exist, try to find similar files
        if not filepath.exists():
            print(f"[DEBUG] Exact file not found, searching for similar files...", flush=True)
            # Try to find files with similar names
            for file in DOWNLOAD_FOLDER.glob('*.*'):
                print(f"[DEBUG] Available file: {file.name}", flush=True)
                if file.name == decoded_filename or decoded_filename in file.name:
                    filepath = file
                    print(f"[DEBUG] Found matching file: {file.name}", flush=True)
                    break
        
        if filepath.exists():
            print(f"[DEBUG] Sending file: {filepath}", flush=True)
            return send_file(filepath, as_attachment=True)
        else:
            print(f"[ERROR] File not found: {filepath}", flush=True)
            # List all files in download folder for debugging
            print(f"[DEBUG] Files in download folder:", flush=True)
            for file in DOWNLOAD_FOLDER.glob('*.*'):
                print(f"  - {file.name}", flush=True)
            return jsonify({'success': False, 'error': 'File not found'}), 404
    except Exception as e:
        print(f"[ERROR] Download file error: {e}", flush=True)
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/manifest.json')
def manifest():
    """PWA manifest"""
    return jsonify({
        "name": "Oracle Download - Universal Video Downloader",
        "short_name": "Oracle Download",
        "description": "Download videos from YouTube, TikTok, Instagram, and 1000+ platforms",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#FFFFFF",
        "theme_color": "#000000",
        "orientation": "portrait-primary",
        "scope": "/",
        "icons": [
            {
                "src": "/static/icons/icon-192.png",
                "sizes": "192x192",
                "type": "image/png",
                "purpose": "any maskable"
            },
            {
                "src": "/static/icons/icon-512.png",
                "sizes": "512x512",
                "type": "image/png",
                "purpose": "any maskable"
            }
        ],
        "categories": ["utilities", "productivity"],
        "screenshots": [],
        "shortcuts": [
            {
                "name": "Download Video",
                "short_name": "Download",
                "description": "Start downloading a video",
                "url": "/",
                "icons": [{"src": "/static/icons/icon-192.png", "sizes": "192x192"}]
            }
        ]
    })

if __name__ == '__main__':
    import os
    print("=" * 60)
    print("Universal Video Downloader")
    print("=" * 60)
    # Get port from environment variable (Railway provides this)
    port = int(os.getenv('PORT', '5000'))
    host = '0.0.0.0'
    print(f"Starting server on {host}:{port}")
    print(f"PORT env variable: {os.getenv('PORT', 'NOT SET')}")
    print("Press Ctrl+C to stop")
    print("=" * 60)
    
    # Start Flask app
    try:
        app.run(debug=False, host=host, port=port, threaded=True)
    except Exception as e:
        print(f"ERROR starting app: {e}")
        import traceback
        traceback.print_exc()
