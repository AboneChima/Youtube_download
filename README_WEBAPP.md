# Universal Video Downloader - Web App

A clean, iOS-inspired web application for downloading videos from multiple platforms including YouTube, TikTok, Instagram, Snapchat, and more.

## Features

- 🎨 Clean iOS-inspired design
- 📱 Fully mobile responsive
- 🌐 Multi-platform support (YouTube, TikTok, Instagram, Snapchat, Twitter, Facebook, Vimeo, Reddit)
- 📥 Multiple quality options
- 🎵 Audio-only downloads
- 📲 Installable as PWA (Progressive Web App)
- ⚡ Real-time download progress
- 🔒 Privacy-focused (no data stored)

## Installation

1. **Install dependencies:**
```bash
py -m pip install -r requirements.txt
```

2. **Run the server:**
```bash
py app.py
```

3. **Open in browser:**
Navigate to `http://localhost:5000`

## Usage

### Web Interface

1. **Paste a video link** from any supported platform
2. **Click "Get Video Info"** to fetch video details
3. **Select your preferred quality** (or choose audio-only)
4. **Click "Download"** to start downloading
5. **Save the file** when complete

### Mobile Installation (PWA)

#### iOS (Safari):
1. Open the app in Safari
2. Tap the Share button
3. Scroll down and tap "Add to Home Screen"
4. Tap "Add" to install

#### Android (Chrome):
1. Open the app in Chrome
2. Tap the three-dot menu
3. Tap "Add to Home Screen" or "Install App"
4. Tap "Install" to confirm

#### Desktop (Chrome/Edge):
1. Open the app in your browser
2. Click the install icon in the address bar
3. Click "Install" to add to your desktop

## Supported Platforms

- ✅ **YouTube** - Regular videos and Shorts
- ✅ **TikTok** - All public videos
- ✅ **Instagram** - Reels, posts, stories
- ✅ **Snapchat** - Spotlight and public content
- ✅ **Twitter/X** - Video tweets
- ✅ **Facebook** - Public videos
- ✅ **Vimeo** - Public videos
- ✅ **Reddit** - Video posts and hosted videos

## Quality Options

The app automatically detects available quality options for each video:
- **Best** - Highest available quality
- **1080p** - Full HD (if available)
- **720p** - HD
- **480p** - Standard definition
- **360p** - Lower quality, smaller file size
- **Audio Only** - MP3 format, 192kbps

## Technical Details

### Backend
- **Framework:** Flask
- **Downloader:** yt-dlp (supports 1000+ sites)
- **API:** RESTful JSON endpoints

### Frontend
- **Design:** iOS-inspired, mobile-first
- **CSS:** Custom, no frameworks
- **JavaScript:** Vanilla JS, no dependencies
- **PWA:** Service Worker for offline functionality

### API Endpoints

```
GET  /                          - Main app interface
POST /api/info                  - Get video information
POST /api/download              - Start download
GET  /api/progress/:id          - Check download progress
GET  /api/download-file/:name   - Retrieve downloaded file
GET  /manifest.json             - PWA manifest
```

## Network Access

To access the app from other devices on your network:

1. Find your computer's IP address:
```bash
ipconfig  # Windows
```

2. Use that IP instead of localhost:
```
http://YOUR_IP_ADDRESS:5000
```

## Deployment

### Local Network
The app runs on `0.0.0.0:5000` by default, making it accessible to all devices on your network.

### Production (Optional)
For production deployment, consider:
- Using a production WSGI server (gunicorn, waitress)
- Setting up HTTPS with SSL certificates
- Configuring proper CORS settings
- Adding rate limiting
- Using a process manager (systemd, supervisor)

Example with waitress:
```bash
py -m pip install waitress
waitress-serve --host=0.0.0.0 --port=5000 app:app
```

## Troubleshooting

### "Could not download video"
- Verify the URL is correct and publicly accessible
- Some platforms may require authentication
- Check if the video is region-restricted

### "No formats available"
- The video may be private or deleted
- Try a different quality option
- Update yt-dlp: `py -m pip install --upgrade yt-dlp`

### Slow downloads
- Download speed depends on your internet connection
- Higher quality videos take longer
- Consider downloading lower quality or audio-only

## Privacy & Security

- ✅ No data is stored on the server
- ✅ Downloads are temporary and can be deleted
- ✅ No tracking or analytics
- ✅ Open source and transparent

## License

Free to use for personal projects.

## Credits

Built with:
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - Universal video downloader
- [Flask](https://flask.palletsprojects.com/) - Web framework
- iOS design inspired by Apple's Human Interface Guidelines
