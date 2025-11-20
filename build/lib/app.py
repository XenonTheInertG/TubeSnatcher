import streamlit as st
import os
import tempfile
import shutil
from utils.downloader import YouTubeDownloader
from utils.validator import validate_youtube_url

# Set page config
st.set_page_config(
    page_title="YouTube Downloader",
    page_icon="📹",
    layout="centered"
)

def main():
    st.title("📹 YouTube Video Downloader")
    st.markdown("Download YouTube videos as MP4 or convert to MP3 audio files")
    
    # Initialize session state
    if 'download_complete' not in st.session_state:
        st.session_state.download_complete = False
    if 'file_path' not in st.session_state:
        st.session_state.file_path = None
    if 'filename' not in st.session_state:
        st.session_state.filename = None
    
    # URL input
    st.subheader("📝 Enter YouTube URL")
    url = st.text_input(
        "YouTube URL:",
        placeholder="https://www.youtube.com/watch?v=...",
        help="Paste the YouTube video URL here"
    )
    
    # Download format selection
    st.subheader("🎯 Select Download Format")
    format_choice = st.radio(
        "Choose format:",
        ["📺 MP4 Video", "🎵 MP3 Audio"],
        help="Select whether to download as video file or audio only"
    )
    
    # Download button
    if st.button("⬇️ Download", type="primary", use_container_width=True):
        if not url:
            st.error("❌ Please enter a YouTube URL")
            return
        
        # Validate URL
        if not validate_youtube_url(url):
            st.error("❌ Please enter a valid YouTube URL")
            return
        
        # Clear previous download state
        st.session_state.download_complete = False
        st.session_state.file_path = None
        st.session_state.filename = None
        
        # Show progress
        progress_placeholder = st.empty()
        status_placeholder = st.empty()
        
        # Initialize temp directory first
        temp_dir = None
        
        try:
            # Initialize downloader
            downloader = YouTubeDownloader()
            
            # Create temporary directory for downloads
            temp_dir = tempfile.mkdtemp()
            
            # Set download format
            is_audio = format_choice == "🎵 MP3 Audio"
            
            # Update status
            status_placeholder.info("🔍 Processing video information...")
            
            # Download the file
            with progress_placeholder.container():
                st.progress(0.1, "📋 Fetching video details...")
                
                # Get video info
                video_info = downloader.get_video_info(url)
                if not video_info:
                    st.error("❌ Could not retrieve video information")
                    return
                
                st.progress(0.3, "⬇️ Starting download...")
                
                # Download file
                file_path = downloader.download(
                    url, 
                    temp_dir, 
                    audio_only=is_audio,
                    progress_callback=lambda p: st.progress(0.3 + (p * 0.7), f"⬇️ Downloading... {p:.1%}")
                )
                
                if file_path and os.path.exists(file_path):
                    # Store in session state
                    st.session_state.file_path = file_path
                    st.session_state.filename = os.path.basename(file_path)
                    st.session_state.download_complete = True
                    
                    progress_placeholder.success("✅ Download completed successfully!")
                    status_placeholder.success(f"📁 File ready: {st.session_state.filename}")
                    
                    # Trigger rerun to show download button
                    st.rerun()
                else:
                    st.error("❌ Download failed. Please try again.")
                    
        except Exception as e:
            st.error(f"❌ Error occurred: {str(e)}")
            # Clean up temp directory on error
            if temp_dir and os.path.exists(temp_dir):
                try:
                    shutil.rmtree(temp_dir)
                except:
                    pass
    
    # Show download button if file is ready
    if st.session_state.download_complete and st.session_state.file_path:
        st.divider()
        st.subheader("📥 Download Your File")
        
        if os.path.exists(st.session_state.file_path):
            with open(st.session_state.file_path, 'rb') as file:
                file_data = file.read()
                
            # Determine MIME type
            mime_type = "audio/mpeg" if st.session_state.filename and st.session_state.filename.endswith('.mp3') else "video/mp4"
            
            st.download_button(
                label=f"📥 Download {st.session_state.filename}",
                data=file_data,
                file_name=st.session_state.filename,
                mime=mime_type,
                use_container_width=True
            )
            
            # Clean up button
            if st.button("🗑️ Clear", help="Clear the downloaded file and start over"):
                try:
                    # Clean up the file
                    if os.path.exists(st.session_state.file_path):
                        # Get parent directory (temp dir) and remove it
                        temp_dir = os.path.dirname(st.session_state.file_path)
                        shutil.rmtree(temp_dir)
                except:
                    pass
                
                # Reset session state
                st.session_state.download_complete = False
                st.session_state.file_path = None
                st.session_state.filename = None
                st.rerun()
        else:
            st.error("❌ File no longer available. Please download again.")
            st.session_state.download_complete = False
            st.session_state.file_path = None
            st.session_state.filename = None
    
    # Footer
    st.divider()
    st.markdown(
        """
        <div style='text-align: center; color: #666; font-size: 0.8em;'>
        <p>⚠️ Please respect copyright laws and only download content you have permission to use.</p>
        </div>
        """, 
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
