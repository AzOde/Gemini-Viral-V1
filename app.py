import streamlit as st
from youtube_transcript_api import YouTubeTranscriptApi
import google.generativeai as genai
import re

# Configure page settings
st.set_page_config(
    page_title="Viral Content Repurposer",
    page_icon="🚀",
    layout="centered"
)

# Custom CSS for better aesthetics
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
        font-weight: bold;
        border-radius: 10px;
        padding: 0.5rem;
    }
    .stTextInput>div>div>input {
        border-radius: 10px;
    }
    .success-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #f0f2f6;
        border: 1px solid #e0e0e0;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

def extract_video_id(url):
    """Extracts the video ID from a YouTube URL."""
    # Examples:
    # https://www.youtube.com/watch?v=VIDEO_ID
    # https://youtu.be/VIDEO_ID
    # https://www.youtube.com/embed/VIDEO_ID
    
    regex = r"(?:v=|\/)([0-9A-Za-z_-]{11}).*"
    match = re.search(regex, url)
    if match:
        return match.group(1)
    return None

def get_transcript(video_id):
    """Fetches the transcript for a given video ID."""
    try:
        ytt_api = YouTubeTranscriptApi()
        fetched_transcript = ytt_api.fetch(video_id)
        # Convert to raw data format (list of dicts)
        transcript_list = fetched_transcript.to_raw_data()
        transcript_text = " ".join([item['text'] for item in transcript_list])
        return transcript_text
    except Exception as e:
        st.error(f"Error fetching transcript: {str(e)}")
        return None

def generate_viral_hooks(transcript_text):
    """Generates viral LinkedIn hooks using Gemini."""
    try:
        # Check for API key
        if "GEMINI_API_KEY" not in st.secrets:
            st.error("Gemini API Key not found. Please add it to .streamlit/secrets.toml")
            return None

        genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        prompt = f"""
        You are a viral content expert for LinkedIn. 
        Analyze the following YouTube video transcript and generate 3 distinct, high-engagement LinkedIn hooks.
        
        The hooks should be:
        1. Attention-grabbing (stop the scroll).
        2. Relevant to the core message of the video.
        3. Formatted for readability (short lines, punchy).
        
        Transcript:
        {transcript_text[:10000]}  # Limit text to avoid token limits if necessary
        
        Output Format:
        Option 1: [Hook]
        
        Option 2: [Hook]
        
        Option 3: [Hook]
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        st.error(f"Error generating content: {str(e)}")
        return None

# Main App UI
st.title("🚀 Viral Content Repurposer")
st.markdown("Turn any YouTube video into viral LinkedIn posts in seconds.")

# Input section
youtube_url = st.text_input("Paste YouTube URL here", placeholder="https://www.youtube.com/watch?v=...")

if st.button("Generate Viral Hooks"):
    if not youtube_url:
        st.warning("Please enter a YouTube URL first.")
    else:
        video_id = extract_video_id(youtube_url)
        
        if video_id:
            with st.spinner("Extracting transcript..."):
                transcript = get_transcript(video_id)
            
            if transcript:
                with st.spinner("Cooking up viral hooks with Gemini..."):
                    hooks = generate_viral_hooks(transcript)
                
                if hooks:
                    st.success("Here are your viral hooks!")
                    st.markdown("---")
                    st.markdown(hooks)
        else:
            st.error("Invalid YouTube URL. Please check and try again.")

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit")
