import yt_dlp
import os
import re
from typing import Optional, Callable, Dict, Any

class YouTubeDownloader:
    """YouTube video downloader using yt-dlp"""
    
    def __init__(self):
        self.progress_callback: Optional[Callable] = None
    
    def _progress_hook(self, d: Dict[str, Any]) -> None:
        """Progress hook for yt-dlp"""
        if self.progress_callback and d['status'] == 'downloading':
            total = d.get('total_bytes') or d.get('total_bytes_estimate')
            downloaded = d.get('downloaded_bytes', 0)
            
            if total and total > 0:
                percentage = downloaded / total
                self.progress_callback(percentage)
    
    def get_video_info(self, url: str) -> Optional[Dict[str, Any]]:
        """Get video information without downloading"""
        try:
            ydl_opts = {
                'quiet': True,
                'no_warnings': True,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                return info
        except Exception as e:
            print(f"Error getting video info: {e}")
            return None
    
    def _sanitize_filename(self, filename: str) -> str:
        """Sanitize filename to remove invalid characters"""
        # Remove or replace invalid characters
        filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
        # Remove multiple spaces and trim
        filename = re.sub(r'\s+', ' ', filename).strip()
        # Limit length
        if len(filename) > 200:
            filename = filename[:200]
        return filename
    
    def download(self, url: str, output_dir: str, audio_only: bool = False, 
                progress_callback: Optional[Callable] = None) -> Optional[str]:
        """Download video or audio from YouTube URL"""
        
        self.progress_callback = progress_callback
        
        try:
            # Base options
            ydl_opts = {
                'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
                'progress_hooks': [self._progress_hook],
                'quiet': True,
                'no_warnings': True,
            }
            
            if audio_only:
                # Audio-only options
                ydl_opts.update({
                    'format': 'bestaudio/best',
                    'postprocessors': [{
                        'key': 'FFmpegExtractAudio',
                        'preferredcodec': 'mp3',
                        'preferredquality': '192',
                    }],
                })
            else:
                # Video options - best quality MP4
                ydl_opts.update({
                    'format': 'best[ext=mp4]/best',
                })
            
            # Download the video/audio
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Get info first to determine filename
                info = ydl.extract_info(url, download=False)
                if not info:
                    return None
                
                # Sanitize title for filename
                title = self._sanitize_filename(info.get('title', 'video'))
                
                # Update output template with sanitized title
                if audio_only:
                    expected_filename = f"{title}.mp3"
                else:
                    expected_filename = f"{title}.mp4"
                
                ydl_opts['outtmpl'] = os.path.join(output_dir, expected_filename)
                
                # Download with updated options
                with yt_dlp.YoutubeDL(ydl_opts) as ydl_download:
                    ydl_download.download([url])
                
                # Find the downloaded file
                expected_path = os.path.join(output_dir, expected_filename)
                
                # Check if file exists (exact match)
                if os.path.exists(expected_path):
                    return expected_path
                
                # If exact match not found, search directory for similar files
                for file in os.listdir(output_dir):
                    file_path = os.path.join(output_dir, file)
                    if os.path.isfile(file_path):
                        # Check if it's the right type of file
                        if audio_only and file.endswith('.mp3'):
                            return file_path
                        elif not audio_only and (file.endswith('.mp4') or file.endswith('.mkv') or file.endswith('.webm')):
                            return file_path
                
                return None
                
        except Exception as e:
            print(f"Download error: {e}")
            return None
