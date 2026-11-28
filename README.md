# Oracle Download 🎥

<div align="center">

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.8+-green)
![License](https://img.shields.io/badge/license-MIT-orange)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)

**A premium, iOS-inspired universal video downloader**

Support for YouTube, TikTok, Instagram, Snapchat, and 1000+ platforms

[Features](#-features) • [Quick Start](#-quick-start) • [Demo](#-demo) • [Documentation](#-documentation)

<img src="https://img.shields.io/badge/Designed_by-Oracle-007AFF?style=for-the-badge" alt="Oracle"/>

</div>

---

## ✨ Features

- 🎨 **Premium iOS Design** - Clean, modern interface following Apple's HIG
- 🌊 **Smooth Animations** - WWDC-inspired motion using 12 principles of UI
- 📱 **PWA Ready** - Install as native app on any device
- 🌐 **1000+ Sites** - YouTube, TikTok, Instagram, Snapchat, and more
- 📥 **Multiple Formats** - Video (MP4) and Audio (MP3) downloads
- ⚡ **Real-time Progress** - Live download tracking with ETA
- 🎭 **Quality Options** - From 1080p down to audio-only
- 🔒 **Privacy First** - No tracking, no data collection
- 📲 **Responsive** - Optimized for mobile, tablet, and desktop
- ♿ **Accessible** - WCAG compliant with keyboard navigation

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YourUsername/oracle-download.git
   cd oracle-download
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   ```
   http://localhost:5000
   ```

That's it! 🎉

## 🎯 Usage

### Web Interface

1. **Paste** a video URL from any supported platform
2. **Click** "Get Video Info" to fetch details
3. **Select** your preferred quality (video or audio-only)
4. **Click** "Download" and save the file

### Install as PWA

#### On Mobile (iOS/Android):
- Tap the Share/Menu button
- Select "Add to Home Screen"
- Enjoy native app experience!

#### On Desktop:
- Click the install icon in the address bar
- Or check your browser's menu for "Install"

## 🌐 Supported Platforms

<table>
<tr>
<td>✅ YouTube</td>
<td>✅ TikTok</td>
<td>✅ Instagram</td>
<td>✅ Snapchat</td>
</tr>
<tr>
<td>✅ Twitter/X</td>
<td>✅ Facebook</td>
<td>✅ Vimeo</td>
<td>✅ Reddit</td>
</tr>
<tr>
<td colspan="4" align="center"><strong>+ 1000 more platforms</strong></td>
</tr>
</table>

## 📱 Screenshots

### Desktop View
Clean, spacious interface with glassmorphism header

### Mobile View
Touch-optimized with smooth animations

### Download Progress
Real-time tracking with beautiful progress bars

## 🎨 Design Philosophy

Oracle Download is built following:

- **Apple's Human Interface Guidelines** - For intuitive, familiar interactions
- **12 Principles of UI Motion** - For delightful animations
- **Mobile-first approach** - For universal device support
- **Accessibility standards** - For inclusive design

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Downloader**: yt-dlp (universal video downloader)
- **Frontend**: Vanilla JavaScript, CSS3
- **Design**: iOS-inspired, custom CSS
- **PWA**: Service Worker, Web Manifest

## 📂 Project Structure

```
oracle-download/
├── app.py                  # Flask application
├── requirements.txt        # Python dependencies
├── templates/
│   └── index.html         # Main UI
├── static/
│   ├── css/
│   │   └── style.css      # iOS-inspired styling
│   ├── js/
│   │   └── app.js         # Frontend logic
│   ├── icons/             # PWA icons
│   └── sw.js              # Service Worker
└── downloads/             # Downloaded files
```

## 🔧 Configuration

### Change Port
Edit `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Change port here
```

### Customize Branding
Edit `templates/index.html` and `static/css/style.css`

## 🌍 Deploy

### Heroku
```bash
heroku create your-app-name
git push heroku main
```

### Vercel
```bash
vercel --prod
```

### Docker
```bash
docker build -t oracle-download .
docker run -p 5000:5000 oracle-download
```

## 📚 Documentation

- [Quick Start Guide](QUICK_START.md) - Get started in 2 minutes
- [Design System](DESIGN_SYSTEM.md) - Complete design documentation
- [Usage Examples](USAGE_EXAMPLES.md) - Real-world scenarios
- [Features List](FEATURES.md) - Detailed feature breakdown

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🐛 Bug Reports

Found a bug? Please open an issue with:
- Description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Screenshots (if applicable)

## ⚖️ Legal Notice

This tool is for downloading videos you have permission to download. Users are responsible for respecting copyright laws and platform terms of service.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - Universal video downloader
- [Flask](https://flask.palletsprojects.com/) - Web framework
- Apple - Design inspiration
- Open source community

## 💬 Support

- 📧 Email: your.email@example.com
- 🐦 Twitter: @YourTwitter
- 💬 Discussions: [GitHub Discussions](https://github.com/YourUsername/oracle-download/discussions)

## ⭐ Star History

If you find this project useful, please consider giving it a star!

---

<div align="center">

**Designed & Crafted by Oracle**

*Following Apple's design excellence*

[⬆ Back to Top](#oracle-download-)

</div>
