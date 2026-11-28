// Snapchat Downloader - Frontend JavaScript

class SnapchatDownloader {
    constructor() {
        this.currentTab = 'spotlight';
        this.initializeElements();
        this.attachEventListeners();
    }
    
    initializeElements() {
        // Sections
        this.welcomeSection = document.getElementById('welcomeSection');
        this.resultsSection = document.getElementById('resultsSection');
        this.resultsContainer = document.getElementById('resultsContainer');
        
        // Inputs
        this.spotlightInput = document.getElementById('spotlightInput');
        this.storyInput = document.getElementById('storyInput');
        this.usernameInput = document.getElementById('usernameInput');
        
        // Buttons
        this.getSnapBtn = document.getElementById('getSnapBtn');
        this.tryAnotherSnapBtn = document.getElementById('tryAnotherSnapBtn');
        this.spotlightPasteBtn = document.getElementById('spotlightPasteBtn');
        this.storyPasteBtn = document.getElementById('storyPasteBtn');
        
        // Tabs
        this.tabBtns = document.querySelectorAll('.tab-btn');
        this.tabContents = document.querySelectorAll('.tab-content');
        
        // Toast
        this.toast = document.getElementById('toast');
        this.toastMessage = document.getElementById('toastMessage');
    }
    
    attachEventListeners() {
        // Tab switching
        this.tabBtns.forEach(btn => {
            btn.addEventListener('click', () => this.switchTab(btn.dataset.tab));
        });
        
        // Paste buttons
        this.spotlightPasteBtn.addEventListener('click', () => this.pasteFromClipboard(this.spotlightInput));
        this.storyPasteBtn.addEventListener('click', () => this.pasteFromClipboard(this.storyInput));
        
        // Get button
        this.getSnapBtn.addEventListener('click', () => this.fetchSnapchatContent());
        
        // Try another
        this.tryAnotherSnapBtn.addEventListener('click', () => this.reset());
        
        // Enter key
        [this.spotlightInput, this.storyInput, this.usernameInput].forEach(input => {
            input.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    e.preventDefault();
                    this.fetchSnapchatContent();
                }
            });
        });
    }
    
    switchTab(tab) {
        this.currentTab = tab;
        
        // Update tab buttons
        this.tabBtns.forEach(btn => {
            if (btn.dataset.tab === tab) {
                btn.classList.add('active');
            } else {
                btn.classList.remove('active');
            }
        });
        
        // Update tab content
        this.tabContents.forEach(content => {
            if (content.id === `${tab}-tab`) {
                content.classList.add('active');
            } else {
                content.classList.remove('active');
            }
        });
    }
    
    async pasteFromClipboard(input) {
        try {
            const text = await navigator.clipboard.readText();
            input.value = text.trim();
            this.showToast('Link pasted!');
        } catch (err) {
            this.showToast('Could not paste from clipboard');
        }
    }
    
    async fetchSnapchatContent() {
        let input = '';
        
        if (this.currentTab === 'spotlight') {
            input = this.spotlightInput.value.trim();
        } else if (this.currentTab === 'story') {
            input = this.storyInput.value.trim();
        } else if (this.currentTab === 'username') {
            input = this.usernameInput.value.trim();
        }
        
        if (!input) {
            this.showToast('Please enter a URL or username');
            return;
        }
        
        // Show loading
        this.setButtonLoading(this.getSnapBtn, true);
        
        try {
            const response = await fetch('/api/info', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ url: input })
            });
            
            const data = await response.json();
            
            if (data.success) {
                this.displayResults(data);
            } else {
                this.showToast(data.error || 'Failed to fetch content');
            }
        } catch (error) {
            this.showToast('Network error. Please try again.');
        } finally {
            this.setButtonLoading(this.getSnapBtn, false);
        }
    }
    
    displayResults(data) {
        this.resultsContainer.innerHTML = '';
        
        if (data.type === 'snapchat_stories') {
            // Multiple stories from username
            this.resultsContainer.innerHTML = `
                <h2 class="results-title">Stories from @${data.username}</h2>
                <p class="results-subtitle">${data.count} ${data.count === 1 ? 'story' : 'stories'} found</p>
                <div class="stories-grid">
                    ${data.stories.map((story, index) => `
                        <div class="story-card">
                            ${story.thumbnail ? `<img src="${story.thumbnail}" alt="Story ${index + 1}">` : '<div class="story-placeholder"></div>'}
                            <button class="download-story-btn" data-url="${story.url}" data-title="${story.title}">
                                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                    <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path>
                                    <polyline points="7 10 12 15 17 10"></polyline>
                                    <line x1="12" y1="15" x2="12" y2="3"></line>
                                </svg>
                                Download
                            </button>
                        </div>
                    `).join('')}
                </div>
            `;
            
            // Attach download handlers
            document.querySelectorAll('.download-story-btn').forEach(btn => {
                btn.addEventListener('click', () => {
                    const url = btn.dataset.url;
                    const title = btn.dataset.title;
                    this.downloadDirectVideo(url, title);
                });
            });
            
        } else {
            // Single video or story
            this.resultsContainer.innerHTML = `
                <div class="video-card">
                    ${data.thumbnail ? `
                        <div class="video-thumbnail">
                            <img src="${data.thumbnail}" alt="${data.title}">
                            <div class="platform-badge">Snapchat</div>
                        </div>
                    ` : ''}
                    
                    <div class="video-details">
                        <h2 class="video-title">${data.title}</h2>
                    </div>
                </div>

                <button class="download-btn" id="downloadSingleBtn" type="button">
                    <span class="btn-text">Download Video</span>
                    <span class="btn-loader"></span>
                </button>
            `;
            
            document.getElementById('downloadSingleBtn').addEventListener('click', () => {
                this.startDownload(data.url || input);
            });
        }
        
        // Show results section
        this.welcomeSection.classList.add('hidden');
        this.resultsSection.classList.remove('hidden');
    }
    
    async downloadDirectVideo(url, title) {
        try {
            const link = document.createElement('a');
            link.href = url;
            link.download = title || 'snapchat_story.mp4';
            link.target = '_blank';
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
            
            this.showToast('Download started!');
        } catch (error) {
            this.showToast('Download failed. Try again.');
        }
    }
    
    async startDownload(url) {
        const downloadBtn = document.getElementById('downloadSingleBtn');
        this.setButtonLoading(downloadBtn, true);
        
        try {
            const response = await fetch('/api/download', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ url: url, quality: 'best', format_type: 'video' })
            });
            
            const data = await response.json();
            
            if (data.success) {
                // Poll for download progress
                this.pollDownloadProgress(data.download_id);
            } else {
                this.showToast(data.error || 'Download failed');
                this.setButtonLoading(downloadBtn, false);
            }
        } catch (error) {
            this.showToast('Network error');
            this.setButtonLoading(downloadBtn, false);
        }
    }
    
    async pollDownloadProgress(downloadId) {
        // Simplified progress polling
        const checkProgress = async () => {
            try {
                const response = await fetch(`/api/progress/${downloadId}`);
                const data = await response.json();
                
                if (data.status === 'complete') {
                    window.location.href = `/api/download/${downloadId}`;
                    this.showToast('Download complete!');
                } else if (data.status === 'error') {
                    this.showToast('Download error');
                } else {
                    setTimeout(checkProgress, 1000);
                }
            } catch (error) {
                console.error('Progress check error:', error);
            }
        };
        
        checkProgress();
    }
    
    reset() {
        this.spotlightInput.value = '';
        this.storyInput.value = '';
        this.usernameInput.value = '';
        this.resultsContainer.innerHTML = '';
        this.welcomeSection.classList.remove('hidden');
        this.resultsSection.classList.add('hidden');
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
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new SnapchatDownloader();
});
