"""
AI Content Creator Studio - Main Application
A professional Streamlit application for generating high-quality content
across multiple platforms (Blog, LinkedIn, Instagram, YouTube)
"""

import streamlit as st
import time
from datetime import datetime
from typing import Optional
from utils.content_generator import (
    generate_content,
    validate_input,
    get_word_count,
    estimate_generation_time,
)
from config import (
    APP_TITLE,
    APP_DESCRIPTION,
    APP_VERSION,
    CONTENT_TYPES,
    TONE_OPTIONS,
    DEFAULT_WORD_LIMIT,
    MIN_WORD_LIMIT,
    MAX_WORD_LIMIT,
)


# Configure Streamlit page
st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for professional styling
st.markdown("""
    <style>
    /* Main container styling */
    .main {
        padding-top: 2rem;
    }
    
    /* Header styling */
    .header-title {
        font-size: 3rem;
        font-weight: 700;
        color: #FF6B6B;
        margin-bottom: 0.5rem;
        text-align: center;
    }
    
    .header-subtitle {
        font-size: 1.1rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    /* Card styling */
    .stCard {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 1rem;
    }
    
    /* Button styling */
    .stButton button {
        background: linear-gradient(135deg, #FF6B6B 0%, #FF8E72 100%);
        color: white;
        font-weight: 600;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        width: 100%;
        transition: all 0.3s ease;
    }
    
    .stButton button:hover {
        box-shadow: 0 4px 12px rgba(255, 107, 107, 0.4);
    }
    
    /* Input styling */
    .stTextInput, .stSelectbox, .stNumberInput, .stTextArea {
        border-radius: 8px;
    }
    
    /* Success message */
    .success-message {
        padding: 1rem;
        border-radius: 8px;
        background-color: #d4edda;
        color: #155724;
        border-left: 4px solid #28a745;
        margin-bottom: 1rem;
    }
    
    /* Error message */
    .error-message {
        padding: 1rem;
        border-radius: 8px;
        background-color: #f8d7da;
        color: #721c24;
        border-left: 4px solid #f5c6cb;
        margin-bottom: 1rem;
    }
    
    /* Info message */
    .info-message {
        padding: 1rem;
        border-radius: 8px;
        background-color: #d1ecf1;
        color: #0c5460;
        border-left: 4px solid #bee5eb;
        margin-bottom: 1rem;
    }
    
    /* Content output box */
    .content-output {
        background: #000000;
        padding: 1.5rem;
        border-radius: 8px;
        border: 1px solid #dee2e6;
        line-height: 1.6;
        font-size: 0.95rem;
    }
    
    /* Statistics */
    .stat-metric {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
        margin-bottom: 1rem;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #000000 0%, #c3cfe2 100%);
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] button {
        border-radius: 8px;
        margin-right: 0.5rem;
    }
    
    /* Divider */
    .divider {
        margin: 2rem 0;
        border-top: 2px solid #eee;
    }
    </style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize session state variables"""
    if 'generated_content' not in st.session_state:
        st.session_state.generated_content = ""
    if 'content_type' not in st.session_state:
        st.session_state.content_type = "blog_post"
    if 'generation_time' not in st.session_state:
        st.session_state.generation_time = 0
    if 'show_success' not in st.session_state:
        st.session_state.show_success = False


def copy_to_clipboard_button(content: str) -> None:
    """
    Display a copy to clipboard button with visual feedback
    
    Args:
        content: The content to copy
    """
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        if st.button("📋 Copy to Clipboard", key="copy_btn", help="Click to copy content to clipboard"):
            # Create a text area for copying
            st.text_area(
                "Copy from here:",
                value=content,
                height=150,
                disabled=True,
                key="copy_area"
            )
            st.success("✅ Content copied! Select and copy from the text area above.")


def display_content_stats(content: str, word_limit: int) -> None:
    """
    Display statistics about the generated content
    
    Args:
        content: The generated content
        word_limit: The word limit specified
    """
    word_count = get_word_count(content)
    char_count = len(content)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="📊 Words",
            value=word_count,
            delta=f"Limit: {word_limit}"
        )
    
    with col2:
        st.metric(
            label="🔤 Characters",
            value=char_count
        )
    
    with col3:
        percentage = (word_count / word_limit * 100) if word_limit > 0 else 0
        st.metric(
            label="📈 Utilization",
            value=f"{percentage:.1f}%"
        )
    
    with col4:
        reading_time = max(1, word_count // 200)  # Assuming 200 words per minute
        st.metric(
            label="⏱️ Read Time",
            value=f"{reading_time} min"
        )


def display_header() -> None:
    """Display the application header"""
    st.markdown("""
        <div class="header-title">
            🤖 AI Content Creator Studio
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <div class="header-subtitle">
            Generate high-quality content across multiple platforms instantly
        </div>
    """, unsafe_allow_html=True)
    
    st.divider()


def sidebar_navigation() -> str:
    """
    Display sidebar navigation and get selected content type
    
    Returns:
        The selected content type ID
    """
    with st.sidebar:
        st.markdown("### 🗂️ Navigation Menu")
        st.markdown("---")
        
        selected_content = st.radio(
            "Select Content Type:",
            options=list(CONTENT_TYPES.keys()),
            help="Choose the type of content you want to generate"
        )
        
        st.markdown("---")
        
        # Sidebar info
        st.markdown("### ℹ️ About This App")
        st.info("""
        **AI Content Creator Studio** helps you generate professional content 
        for different platforms with customized tone and style.
        
        **Features:**
        - Multiple content types
        - Customizable tone & audience
        - Word count control
        - Copy-to-clipboard
        
        **Version:** """ + APP_VERSION)
        
        st.markdown("---")
        st.markdown("""
        <div style='text-align: center; color: gray; font-size: 0.8rem;'>
        Made with ❤️ using Streamlit
        </div>
        """, unsafe_allow_html=True)
        
        return CONTENT_TYPES[selected_content]


def get_input_parameters(content_type: str) -> dict:
    """
    Get input parameters from the user
    
    Args:
        content_type: The selected content type
        
    Returns:
        Dictionary containing all input parameters
    """
    st.markdown("### 📝 Content Parameters")
    
    col1, col2 = st.columns(2)
    
    with col1:
        topic = st.text_input(
            "📌 Topic",
            placeholder="Enter your content topic...",
            help="The main subject you want to write about",
            max_chars=200
        )
    
    with col2:
        tone = st.selectbox(
            "💬 Tone",
            options=TONE_OPTIONS,
            help="The writing style for your content"
        )
    
    col3, col4 = st.columns(2)
    
    with col3:
        default_limit = DEFAULT_WORD_LIMIT.get(content_type, 500)
        min_limit = MIN_WORD_LIMIT.get(content_type, 50)
        max_limit = MAX_WORD_LIMIT.get(content_type, 2000)
        
        word_limit = st.number_input(
            "📏 Word Limit",
            min_value=min_limit,
            max_value=max_limit,
            value=default_limit,
            help=f"Target word count (between {min_limit} and {max_limit})"
        )
    
    with col4:
        audience = st.text_input(
            "👥 Target Audience",
            placeholder="e.g., Business professionals, Beginners...",
            help="Who is this content for?",
            max_chars=100
        )
    
    return {
        "topic": topic,
        "tone": tone,
        "word_limit": word_limit,
        "audience": audience,
    }


def main():
    """Main application function"""
    
    # Initialize session state
    initialize_session_state()
    
    # Display header
    display_header()
    
    # Sidebar navigation
    selected_content_type = sidebar_navigation()
    st.session_state.content_type = selected_content_type
    
    # Get content type display name
    content_type_name = [k for k, v in CONTENT_TYPES.items() if v == selected_content_type][0]
    
    # Display current selection
    st.markdown(f"### {content_type_name}")
    st.markdown("Fill in the details below and generate your content.")
    st.divider()
    
    # Get user inputs
    params = get_input_parameters(selected_content_type)
    
    st.divider()
    
    # Generate button
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col2:
        if st.button("🚀 Generate Content", use_container_width=True, type="primary"):
            # Validate inputs
            is_valid, error_msg = validate_input(
                params["topic"],
                params["tone"],
                params["word_limit"],
                params["audience"],
                selected_content_type
            )
            
            if not is_valid:
                st.error(error_msg)
            else:
                # Show loading state
                with st.spinner("🔄 Generating your content..."):
                    start_time = time.time()
                    
                    try:
                        # Generate content
                        generated = generate_content(
                            topic=params["topic"],
                            tone=params["tone"],
                            word_limit=params["word_limit"],
                            audience=params["audience"],
                            content_type=selected_content_type
                        )
                        
                        end_time = time.time()
                        st.session_state.generated_content = generated
                        st.session_state.generation_time = end_time - start_time
                        st.session_state.show_success = True
                        
                    except Exception as e:
                        st.error(f"❌ Error generating content: {str(e)}")
    
    st.divider()
    
    # Display generated content
    if st.session_state.generated_content:
        st.markdown("### 📄 Generated Content")
        
        # Display success message
        if st.session_state.show_success:
            st.success(f"✅ Content generated successfully in {st.session_state.generation_time:.2f} seconds!")
            st.session_state.show_success = False
        
        # Display the content in a formatted box
        st.markdown(f"""
            <div class="content-output">
            {st.session_state.generated_content}
            </div>
        """, unsafe_allow_html=True)
        
        # Display statistics
        st.markdown("### 📊 Content Statistics")
        display_content_stats(st.session_state.generated_content, params["word_limit"])
        
        # Copy to clipboard
        st.markdown("### 💾 Export")
        copy_to_clipboard_button(st.session_state.generated_content)
        
        # Additional actions
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🔄 Generate Again", use_container_width=True):
                st.rerun()
        
        with col2:
            if st.button("🗑️ Clear Content", use_container_width=True):
                st.session_state.generated_content = ""
                st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; color: gray; font-size: 0.85rem; margin-top: 2rem;'>
        <p>🔒 Your content is generated locally and never stored on our servers.</p>
        <p>Made with ❤️ | Version """ + APP_VERSION + """</p>
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
