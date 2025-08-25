# YouTube Video Downloader

## Overview

A simple YouTube video downloader built with Streamlit that allows users to download YouTube videos as MP4 files or convert them to MP3 audio files. The application provides a clean web interface for entering YouTube URLs, selecting download formats, and downloading content locally.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Streamlit Web Interface**: Uses Streamlit framework for the web UI, providing a simple and interactive interface with form inputs, radio buttons, and download functionality
- **Session State Management**: Maintains download progress and file information across user interactions using Streamlit's session state
- **Component-Based Layout**: Organized with clear sections for URL input, format selection, and download controls

### Backend Architecture
- **Modular Design**: Separated into utility modules for specific functionality (downloader, validator)
- **YouTubeDownloader Class**: Core downloading functionality using yt-dlp library with progress tracking and filename sanitization
- **URL Validation**: Dedicated validator module that supports multiple YouTube URL formats including standard, mobile, shortened, and embedded URLs
- **Progress Tracking**: Built-in progress callback system for real-time download status updates

### Data Processing
- **Video Information Extraction**: Retrieves video metadata without downloading for validation and display purposes
- **Filename Sanitization**: Automatically cleans video titles to create valid filenames by removing invalid characters and limiting length
- **Format Conversion**: Supports both video (MP4) and audio-only (MP3) download formats

### Error Handling
- **URL Validation**: Multi-pattern regex validation with fallback URL parsing to ensure valid YouTube URLs
- **Download Error Management**: Exception handling for network issues, unavailable videos, and file system errors
- **User Feedback**: Clear error messages and status updates through the Streamlit interface

## External Dependencies

### Core Libraries
- **yt-dlp**: Primary library for downloading YouTube content and extracting video information
- **Streamlit**: Web framework for creating the user interface and handling user interactions

### Python Standard Libraries
- **os**: File system operations and path management
- **re**: Regular expression operations for URL validation and filename sanitization
- **tempfile**: Temporary file handling for download operations
- **shutil**: File operations and cleanup
- **urllib.parse**: URL parsing and validation utilities
- **typing**: Type hints for better code documentation and IDE support

### Media Processing
- The application relies on yt-dlp's built-in media processing capabilities for format conversion and video/audio extraction without additional media processing libraries.