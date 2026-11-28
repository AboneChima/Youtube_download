#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Quick test script to validate the app setup
"""

import sys
import os
from pathlib import Path

def test_imports():
    """Test if all required modules are installed"""
    print("Testing imports...")
    errors = []
    
    try:
        import flask
        print("  ✓ Flask installed")
    except ImportError:
        errors.append("Flask not installed")
        print("  ✗ Flask not installed")
    
    try:
        import flask_cors
        print("  ✓ Flask-CORS installed")
    except ImportError:
        errors.append("Flask-CORS not installed")
        print("  ✗ Flask-CORS not installed")
    
    try:
        import yt_dlp
        print("  ✓ yt-dlp installed")
    except ImportError:
        errors.append("yt-dlp not installed")
        print("  ✗ yt-dlp not installed")
    
    return errors

def test_files():
    """Test if all required files exist"""
    print("\nTesting file structure...")
    errors = []
    
    required_files = [
        'app.py',
        'templates/index.html',
        'static/css/style.css',
        'static/js/app.js',
        'static/sw.js',
        'static/icons/icon-192.svg',
        'static/icons/icon-512.svg',
    ]
    
    for file_path in required_files:
        path = Path(file_path)
        if path.exists():
            print(f"  ✓ {file_path}")
        else:
            errors.append(f"Missing file: {file_path}")
            print(f"  ✗ {file_path}")
    
    return errors

def test_directories():
    """Test if required directories exist"""
    print("\nTesting directories...")
    errors = []
    
    required_dirs = [
        'templates',
        'static',
        'static/css',
        'static/js',
        'static/icons',
        'downloads',
    ]
    
    for dir_path in required_dirs:
        path = Path(dir_path)
        if path.exists() and path.is_dir():
            print(f"  ✓ {dir_path}/")
        else:
            # Try to create if missing
            try:
                path.mkdir(exist_ok=True, parents=True)
                print(f"  ✓ {dir_path}/ (created)")
            except:
                errors.append(f"Cannot create directory: {dir_path}")
                print(f"  ✗ {dir_path}/")
    
    return errors

def main():
    """Run all tests"""
    print("=" * 60)
    print("Universal Video Downloader - Setup Test")
    print("=" * 60)
    print()
    
    all_errors = []
    
    # Run tests
    all_errors.extend(test_imports())
    all_errors.extend(test_files())
    all_errors.extend(test_directories())
    
    # Summary
    print("\n" + "=" * 60)
    if not all_errors:
        print("✅ All tests passed! You're ready to go!")
        print("\nTo start the app, run:")
        print("  py app.py")
        print("\nOr double-click:")
        print("  start_server.bat")
    else:
        print("❌ Some tests failed:")
        for error in all_errors:
            print(f"  - {error}")
        print("\nTo fix, run:")
        print("  py -m pip install -r requirements.txt")
    print("=" * 60)
    
    return 0 if not all_errors else 1

if __name__ == "__main__":
    sys.exit(main())
