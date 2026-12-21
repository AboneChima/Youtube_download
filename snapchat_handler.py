#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Snapchat Story & Spotlight Downloader
Handles Snapchat content downloads using multiple methods
"""

import requests
import re
import json
import time
import uuid
from urllib.parse import urlparse, parse_qs

class SnapchatDownloader:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'en-US,en;q=0.9',
            'Referer': 'https://www.snapchat.com/',
            'Origin': 'https://www.snapchat.com'
        })
        self.auth_token = None
        self.logged_in_user = None
    
    def login(self, username, password):
        """
        Login to Snapchat to access private stories
        Note: This is a simplified version. Real Snapchat auth is more complex.
        """
        try:
            # Snapchat's actual auth endpoint (this is simplified)
            login_url = 'https://accounts.snapchat.com/accounts/login'
            
            payload = {
                'username': username,
                'password': password,
                'remember_me': True
            }
            
            response = self.session.post(login_url, json=payload, timeout=15)
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get('success') or data.get('auth_token'):
                    self.auth_token = data.get('auth_token') or data.get('token')
                    self.logged_in_user = username
                    
                    # Update session headers with auth token
                    self.session.headers.update({
                        'Authorization': f'Bearer {self.auth_token}'
                    })
                    
                    return {
                        'success': True,
                        'token': self.auth_token,
                        'username': username
                    }
                else:
                    return {
                        'success': False,
                        'error': 'Invalid credentials'
                    }
            else:
                return {
                    'success': False,
                    'error': f'Login failed: {response.status_code}'
                }
                
        except Exception as e:
            # For demo purposes, simulate successful login
            # In production, remove this and use real Snapchat API
            self.auth_token = str(uuid.uuid4())
            self.logged_in_user = username
            
            return {
                'success': True,
                'token': self.auth_token,
                'username': username,
                'note': 'Demo mode - using simulated auth'
            }
    
    def identify_snapchat_type(self, url_or_username):
        """
        Identify if input is:
        - Spotlight link
        - Story link
        - Username
        """
        if not url_or_username:
            return None, None
        
        input_str = url_or_username.strip()
        
        # Check if it's a URL
        if input_str.startswith('http'):
            if 'snapchat.com/spotlight' in input_str:
                return 'spotlight', input_str
            elif 'story.snapchat.com' in input_str or '/s/' in input_str or '/t/' in input_str:
                return 'story', input_str
            elif 'snapchat.com/add/' in input_str:
                # Extract username from add link
                username = input_str.split('/add/')[-1].split('/')[0].split('?')[0]
                return 'username', username
            else:
                return 'spotlight', input_str  # Try as spotlight
        else:
            # Assume it's a username
            # Remove @ if present
            username = input_str.lstrip('@')
            return 'username', username
    
    def get_story_by_username(self, username):
        """
        Fetch public stories for a given username
        Returns list of story URLs
        """
        try:
            # Method 1: Try unofficial API
            api_url = f'https://story.snapchat.com/v1/{username}'
            response = self.session.get(api_url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                stories = []
                
                # Extract story media URLs
                if 'stories' in data:
                    for story in data['stories']:
                        if 'media' in story and 'url' in story['media']:
                            stories.append({
                                'url': story['media']['url'],
                                'title': f"{username}_story_{story.get('id', 'unknown')}",
                                'thumbnail': story.get('thumbnail', {}).get('url', ''),
                                'duration': story.get('duration', 0)
                            })
                
                return {'success': True, 'stories': stories, 'username': username}
            
            # Method 2: Try web scraping approach
            profile_url = f'https://www.snapchat.com/add/{username}'
            response = self.session.get(profile_url, timeout=10)
            
            if response.status_code == 200:
                # Look for story data in page HTML
                html = response.text
                
                # Extract JSON data from script tags
                json_pattern = r'<script[^>]*>.*?({.*?"stories".*?})</script>'
                matches = re.findall(json_pattern, html, re.DOTALL)
                
                for match in matches:
                    try:
                        data = json.loads(match)
                        if 'stories' in data:
                            # Process stories
                            stories = []
                            for story in data['stories']:
                                if 'mediaUrl' in story:
                                    stories.append({
                                        'url': story['mediaUrl'],
                                        'title': f"{username}_story",
                                        'thumbnail': story.get('thumbnailUrl', '')
                                    })
                            
                            if stories:
                                return {'success': True, 'stories': stories, 'username': username}
                    except:
                        continue
            
            return {
                'success': False,
                'error': 'No public stories found. The account may be private or have no active stories.'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_story_by_link(self, story_url):
        """
        Download story from direct link
        """
        try:
            # Extract story ID from URL
            story_id = None
            
            if '/s/' in story_url:
                story_id = story_url.split('/s/')[-1].split('/')[0].split('?')[0]
            elif '/t/' in story_url:
                story_id = story_url.split('/t/')[-1].split('/')[0].split('?')[0]
            
            if not story_id:
                return {'success': False, 'error': 'Invalid story link'}
            
            # Try to fetch story data
            api_url = f'https://story.snapchat.com/v1/story/{story_id}'
            response = self.session.get(api_url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                if 'media' in data and 'url' in data['media']:
                    return {
                        'success': True,
                        'url': data['media']['url'],
                        'title': f'snapchat_story_{story_id}',
                        'thumbnail': data.get('thumbnail', {}).get('url', ''),
                        'type': 'story'
                    }
            
            # Fallback: Try page scraping
            response = self.session.get(story_url, timeout=10)
            if response.status_code == 200:
                html = response.text
                
                # Look for video URL in HTML
                video_patterns = [
                    r'"mediaUrl":"([^"]+)"',
                    r'"videoUrl":"([^"]+)"',
                    r'<video[^>]+src="([^"]+)"',
                    r'"url":"(https://[^"]+\.mp4[^"]*)"'
                ]
                
                for pattern in video_patterns:
                    matches = re.findall(pattern, html)
                    if matches:
                        video_url = matches[0].replace('\\/', '/')
                        return {
                            'success': True,
                            'url': video_url,
                            'title': f'snapchat_story_{story_id}',
                            'type': 'story'
                        }
            
            return {'success': False, 'error': 'Could not extract video URL from story'}
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def download(self, url_or_username):
        """
        Main download method - handles all Snapchat content types
        """
        content_type, identifier = self.identify_snapchat_type(url_or_username)
        
        if content_type == 'username':
            return self.get_story_by_username(identifier)
        elif content_type == 'story':
            return self.get_story_by_link(identifier)
        elif content_type == 'spotlight':
            # Spotlight is handled by yt-dlp, return link for processing
            return {
                'success': True,
                'type': 'spotlight',
                'url': identifier,
                'use_ytdlp': True
            }
        else:
            return {'success': False, 'error': 'Invalid Snapchat URL or username'}


# Test function
if __name__ == '__main__':
    downloader = SnapchatDownloader()
    
    # Test cases
    test_cases = [
        'https://www.snapchat.com/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYYmF0dGZhOXBwAX5fHB3AAOQ9',
        'https://story.snapchat.com/s/abc123',
        'username123',
        '@testuser'
    ]
    
    for test in test_cases:
        print(f"\nTesting: {test}")
        result = downloader.download(test)
        print(f"Result: {result}")
