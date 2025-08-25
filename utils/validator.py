import re
from urllib.parse import urlparse, parse_qs

def validate_youtube_url(url: str) -> bool:
    """
    Validate if the given URL is a valid YouTube URL
    
    Args:
        url (str): The URL to validate
        
    Returns:
        bool: True if valid YouTube URL, False otherwise
    """
    if not url or not isinstance(url, str):
        return False
    
    # Clean the URL
    url = url.strip()
    
    # List of valid YouTube URL patterns
    youtube_patterns = [
        r'^https?://(www\.)?youtube\.com/watch\?v=[\w-]+',
        r'^https?://(www\.)?youtube\.com/embed/[\w-]+',
        r'^https?://(www\.)?youtube\.com/v/[\w-]+',
        r'^https?://youtu\.be/[\w-]+',
        r'^https?://(www\.)?youtube\.com/watch\?.*v=[\w-]+',
        r'^https?://m\.youtube\.com/watch\?v=[\w-]+',
    ]
    
    # Check if URL matches any of the patterns
    for pattern in youtube_patterns:
        if re.match(pattern, url, re.IGNORECASE):
            return True
    
    # Additional validation using URL parsing
    try:
        parsed_url = urlparse(url)
        
        # Check domain
        valid_domains = [
            'youtube.com', 'www.youtube.com', 'm.youtube.com',
            'youtu.be', 'www.youtu.be'
        ]
        
        if parsed_url.netloc.lower() not in valid_domains:
            return False
        
        # For youtu.be format
        if 'youtu.be' in parsed_url.netloc:
            # Path should contain video ID
            path_parts = parsed_url.path.strip('/').split('/')
            if len(path_parts) >= 1 and len(path_parts[0]) >= 10:
                return True
        
        # For youtube.com format
        elif 'youtube.com' in parsed_url.netloc:
            # Check for video ID in query parameters
            query_params = parse_qs(parsed_url.query)
            if 'v' in query_params and query_params['v'][0]:
                video_id = query_params['v'][0]
                # YouTube video IDs are typically 11 characters long
                if len(video_id) >= 10:
                    return True
            
            # Check for embed format
            if '/embed/' in parsed_url.path:
                path_parts = parsed_url.path.split('/embed/')
                if len(path_parts) > 1 and len(path_parts[1]) >= 10:
                    return True
            
            # Check for /v/ format
            if '/v/' in parsed_url.path:
                path_parts = parsed_url.path.split('/v/')
                if len(path_parts) > 1 and len(path_parts[1]) >= 10:
                    return True
        
        return False
        
    except Exception:
        return False

def extract_video_id(url: str) -> str:
    """
    Extract video ID from YouTube URL
    
    Args:
        url (str): YouTube URL
        
    Returns:
        str: Video ID or empty string if not found
    """
    if not validate_youtube_url(url):
        return ""
    
    try:
        parsed_url = urlparse(url)
        
        # For youtu.be format
        if 'youtu.be' in parsed_url.netloc:
            return parsed_url.path.strip('/').split('/')[0]
        
        # For youtube.com format
        elif 'youtube.com' in parsed_url.netloc:
            # Check query parameters first
            query_params = parse_qs(parsed_url.query)
            if 'v' in query_params:
                return query_params['v'][0]
            
            # Check embed format
            if '/embed/' in parsed_url.path:
                return parsed_url.path.split('/embed/')[1].split('/')[0]
            
            # Check /v/ format
            if '/v/' in parsed_url.path:
                return parsed_url.path.split('/v/')[1].split('/')[0]
        
        return ""
        
    except Exception:
        return ""
