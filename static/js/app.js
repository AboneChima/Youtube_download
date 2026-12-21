// Universal Video Downloader - Frontend JavaScript

class VideoDownloader {
    constructor() {
        this.currentUrl = null;
        this.currentQuality = 'best';
        this.currentFormatType = 'video';
        this.downloadId = null;
        
        this.initializeElements();
        this.attachEventListeners();
    }
    
    initializeElements() {
        // Sections
        this.welcomeSection = document.getElementById('welcomeSection');
        this.videoInfoSection = document.getElementById('videoInfoSection');
        this.progressSection = document.getElementById('progressSection');
        this.completeSection = document.getElementById('completeSection');
        
        // Inputs & Buttons
        this.urlInput = document.getElementById('urlInput');
        this.pasteBtn = document.getElementById('pasteBtn');
        this.getInfoBtn = document.getElementById('getInfoBtn');
        this.downloadBtn = document.getElementById('downloadBtn');
        this.tryAnotherBtn = document.getElementById('tryAnotherBtn');
        this.downloadAnotherBtn = document.getElementById('downloadAnotherBtn');
        this.saveFileBtn = document.getElementById('saveFileBtn');
        
        // Header buttons
        this.installBtn = document.getElementById('installBtn');
        
        // Video info elements
        this.videoThumbnail = document.getElementById('videoThumbnail');
        this.thumbnailImg = document.getElementById('thumbnailImg');
        this.platformBadge = document.getElementById('platformBadge');
        this.videoTitle = document.getElementById('videoTitle');
        this.videoUploader = document.getElementById('videoUploader');
        this.videoDuration = document.getElementById('videoDuration');
        this.qualityGrid = document.getElementById('qualityGrid');
        
        // Progress elements
        this.progressTitle = document.getElementById('progressTitle');
        this.progressBar = document.getElementById('progressBar');
        this.progressPercent = document.getElementById('progressPercent');
        this.progressSpeed = document.getElementById('progressSpeed');
        this.progressETA = document.getElementById('progressETA');
        
        // Complete elements
        this.completeFilename = document.getElementById('completeFilename');
        
        // Toast
        this.toast = document.getElementById('toast');
        this.toastMessage = document.getElementById('toastMessage');
    }
    
    attachEventListeners() {
        this.pasteBtn.addEventListener('click', (e) => {
            e.preventDefault();
            this.pasteFromClipboard();
        });
        
        this.getInfoBtn.addEventListener('click', (e) => {
            e.preventDefault();
            this.getVideoInfo();
        });
        
        this.downloadBtn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            console.log('Download button clicked!');
            this.startDownload();
        }, true);
        
        this.tryAnotherBtn.addEventListener('click', (e) => {
            e.preventDefault();
            this.reset();
        });
        
        this.downloadAnotherBtn.addEventListener('click', (e) => {
            e.preventDefault();
            this.reset();
        });
        
        this.saveFileBtn.addEventListener('click', (e) => {
            e.preventDefault();
            this.saveFile();
        });
        
        // Allow Enter key to submit
        this.urlInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                e.preventDefault();
                this.getVideoInfo();
            }
        });
        
        // PWA Installation
        this.setupPWAInstall();
    }
    
    setupPWAInstall() {
        let deferredPrompt;
        
        // Show button by default
        this.installBtn.classList.remove('hidden');
        
        // Listen for the beforeinstallprompt event
        window.addEventListener('beforeinstallprompt', (e) => {
            e.preventDefault();
            deferredPrompt = e;
            // Keep the install button visible
            this.installBtn.classList.remove('hidden');
        });
        
        // Handle install button click
        this.installBtn.addEventListener('click', async () => {
            if (!deferredPrompt) {
                // If PWA not installable, show helpful message
                if (window.matchMedia('(display-mode: standalone)').matches) {
                    this.showToast('App is already installed');
                } else {
                    this.showToast('Install this app: Use browser menu → Install App');
                }
                return;
            }
            
            // Show the install prompt
            deferredPrompt.prompt();
            
            // Wait for the user to respond
            const { outcome } = await deferredPrompt.userChoice;
            
            if (outcome === 'accepted') {
                this.showToast('App installed successfully!');
                this.installBtn.classList.add('hidden');
            }
            
            // Clear the deferred prompt
            deferredPrompt = null;
        });
        
        // Hide button if already installed
        window.addEventListener('appinstalled', () => {
            this.installBtn.classList.add('hidden');
            this.showToast('App installed successfully!');
        });
        
        // Check if already in standalone mode (installed)
        if (window.matchMedia('(display-mode: standalone)').matches) {
            this.installBtn.classList.add('hidden');
        }
    }
    
    async pasteFromClipboard() {
        try {
            const text = await navigator.clipboard.readText();
            this.urlInput.value = text.trim();
            this.showToast('Link pasted!');
        } catch (err) {
            this.showToast('Could not access clipboard');
        }
    }
    
    async getVideoInfo() {
        const url = this.urlInput.value.trim();
        
        if (!url) {
            this.showToast('Please enter a video URL');
            return;
        }
        
        // Validate URL
        if (!this.isValidUrl(url)) {
            this.showToast('Please enter a valid URL');
            return;
        }
        
        this.currentUrl = url;
        this.setButtonLoading(this.getInfoBtn, true);
        
        try {
            const response = await fetch('/api/info', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ url })
            });
            
            const data = await response.json();
            
            if (data.success) {
                this.displayVideoInfo(data);
            } else {
                this.showToast(`Error: ${data.error}`);
            }
        } catch (error) {
            this.showToast('Failed to fetch video info');
            console.error(error);
        } finally {
            this.setButtonLoading(this.getInfoBtn, false);
        }
    }
    
    displayVideoInfo(data) {
        // Set thumbnail
        this.thumbnailImg.src = data.thumbnail || '/static/icons/placeholder.svg';
        
        // Set platform badge
        this.platformBadge.textContent = data.platform;
        
        // Set video details
        this.videoTitle.textContent = data.title;
        this.videoUploader.textContent = data.uploader;
        this.videoDuration.textContent = this.formatDuration(data.duration);
        
        // Store current URL
        this.currentUrl = data.url || this.urlInput.value.trim();
        
        // Create quality buttons - only show available qualities
        this.qualityGrid.innerHTML = '';
        
        // For TikTok, Instagram, etc. - just show best quality
        if (data.platform === 'TikTok' || data.platform === 'Instagram' || 
            data.platform === 'Snapchat' || data.platform === 'Twitter/X') {
            
            // Only show best quality and audio
            const bestBtn = this.createQualityButton('Best', 'video', true);
            const audioBtn = this.createQualityButton('Audio Only', 'audio', false);
            
            this.qualityGrid.appendChild(bestBtn);
            this.qualityGrid.appendChild(audioBtn);
            
        } else {
            // For YouTube and others, show available qualities
            if (data.formats_available && data.formats_available.length > 0) {
                data.formats_available.forEach((format, index) => {
                    const btn = this.createQualityButton(
                        format.quality, 
                        format.type, 
                        index === 0
                    );
                    this.qualityGrid.appendChild(btn);
                });
            } else {
                // Fallback if no formats
                const bestBtn = this.createQualityButton('Best', 'video', true);
                const audioBtn = this.createQualityButton('Audio Only', 'audio', false);
                this.qualityGrid.appendChild(bestBtn);
                this.qualityGrid.appendChild(audioBtn);
            }
        }
        
        // Show video info section
        this.showSection('videoInfo');
    }
    
    createQualityButton(quality, type, isSelected) {
        const btn = document.createElement('button');
        btn.className = 'quality-btn';
        if (isSelected) btn.classList.add('selected');
        
        // Simple text display - no emoji
        btn.textContent = quality;
        btn.dataset.quality = quality;
        btn.dataset.type = type;
        
        if (isSelected) {
            this.currentQuality = quality;
            this.currentFormatType = type;
            
            // Set initial button text
            const downloadBtnText = this.downloadBtn.querySelector('.btn-text');
            if (type === 'audio') {
                downloadBtnText.textContent = 'Download Audio';
            } else {
                downloadBtnText.textContent = 'Download Video';
            }
        }
        
        btn.addEventListener('click', () => {
            document.querySelectorAll('.quality-btn').forEach(b => b.classList.remove('selected'));
            btn.classList.add('selected');
            this.currentQuality = btn.dataset.quality;
            this.currentFormatType = btn.dataset.type;
            
            // Update download button text based on selection
            const downloadBtnText = this.downloadBtn.querySelector('.btn-text');
            if (btn.dataset.type === 'audio') {
                downloadBtnText.textContent = 'Download Audio';
            } else {
                downloadBtnText.textContent = 'Download Video';
            }
        });
        
        return btn;
    }
    
    async startDownload() {
        console.log('startDownload called');
        console.log('Current URL:', this.currentUrl);
        console.log('Current Quality:', this.currentQuality);
        console.log('Current Format Type:', this.currentFormatType);
        
        if (!this.currentUrl) {
            this.showToast('Please get video info first');
            return;
        }
        
        // Disable button
        this.setButtonLoading(this.downloadBtn, true);
        
        try {
            console.log('Sending download request...');
            const response = await fetch('/api/download', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    url: this.currentUrl,
                    quality: this.currentQuality || 'best',
                    format_type: this.currentFormatType || 'video'
                })
            });
            
            const data = await response.json();
            console.log('Download response:', data);
            console.log('Success:', data.success);
            console.log('Download ID:', data.download_id);
            
            if (data.success) {
                this.downloadId = data.download_id;
                console.log('Showing progress section...');
                this.showSection('progress');
                this.trackProgress();
            } else {
                console.error('Download failed:', data.error);
                this.showToast(`Error: ${data.error || 'Unknown error'}`);
                this.setButtonLoading(this.downloadBtn, false);
            }
        } catch (error) {
            console.error('Download error:', error);
            this.showToast('Failed to start download');
            this.setButtonLoading(this.downloadBtn, false);
        }
    }
    
    async trackProgress() {
        const checkProgress = async () => {
            try {
                const response = await fetch(`/api/progress/${this.downloadId}`);
                const data = await response.json();
                
                console.log('Progress status:', data.status, 'Progress:', data.progress);
                
                if (data.status === 'downloading' || data.status === 'processing') {
                    // Update progress UI
                    const progress = data.progress || 0;
                    this.progressBar.style.width = `${progress}%`;
                    this.progressPercent.textContent = `${Math.round(progress)}%`;
                    this.progressSpeed.textContent = data.speed || '';
                    this.progressETA.textContent = data.eta ? `ETA: ${data.eta}` : '';
                    
                    if (data.status === 'processing') {
                        this.progressTitle.textContent = 'Processing...';
                    }
                    
                    setTimeout(checkProgress, 500);
                } else if (data.status === 'completed' || data.status === 'complete') {
                    console.log('Download completed!', data.filename);
                    this.completeFilename.textContent = data.filename;
                    this.saveFileBtn.dataset.filename = data.filename;
                    this.showSection('complete');
                } else if (data.status === 'error') {
                    this.showToast(`Download failed: ${data.error}`);
                    this.reset();
                } else if (data.status === 'not_found') {
                    console.error('Download ID not found');
                    this.showToast('Download session expired');
                    this.reset();
                } else {
                    console.log('Unknown status:', data.status);
                    setTimeout(checkProgress, 1000);
                }
            } catch (error) {
                console.error('Error tracking progress:', error);
                setTimeout(checkProgress, 1000);
            }
        };
        
        checkProgress();
    }
    
    saveFile() {
        const filename = this.saveFileBtn.dataset.filename;
        if (filename) {
            window.location.href = `/api/download-file/${encodeURIComponent(filename)}`;
            this.showToast('Downloading file...');
        }
    }
    
    showSection(section) {
        // Hide all sections
        this.welcomeSection.classList.add('hidden');
        this.videoInfoSection.classList.add('hidden');
        this.progressSection.classList.add('hidden');
        this.completeSection.classList.add('hidden');
        
        // Show requested section
        switch (section) {
            case 'welcome':
                this.welcomeSection.classList.remove('hidden');
                break;
            case 'videoInfo':
                this.videoInfoSection.classList.remove('hidden');
                break;
            case 'progress':
                this.progressSection.classList.remove('hidden');
                break;
            case 'complete':
                this.completeSection.classList.remove('hidden');
                break;
        }
        
        // Scroll to top
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }
    
    reset() {
        this.currentUrl = null;
        this.currentQuality = 'best';
        this.currentFormatType = 'video';
        this.downloadId = null;
        this.urlInput.value = '';
        this.progressBar.style.width = '0%';
        this.showSection('welcome');
    }
    
    setButtonLoading(button, loading) {
        if (loading) {
            button.classList.add('loading');
            button.disabled = true;
        } else {
            button.classList.remove('loading');
            button.disabled = false;
        }
    }
    
    showToast(message) {
        this.toastMessage.textContent = message;
        this.toast.classList.remove('hidden');
        
        setTimeout(() => {
            this.toast.classList.add('hidden');
        }, 3000);
    }
    
    isValidUrl(string) {
        try {
            new URL(string);
            return true;
        } catch (_) {
            return false;
        }
    }
    
    formatDuration(seconds) {
        if (!seconds) return 'Unknown';
        
        const hours = Math.floor(seconds / 3600);
        const minutes = Math.floor((seconds % 3600) / 60);
        const secs = Math.floor(seconds % 60);
        
        if (hours > 0) {
            return `${hours}:${String(minutes).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
        } else {
            return `${minutes}:${String(secs).padStart(2, '0')}`;
        }
    }
}

// Initialize app when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    new VideoDownloader();
});

// Register service worker for PWA
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('/static/sw.js')
            .catch(err => console.log('Service Worker registration failed:', err));
    });
}
