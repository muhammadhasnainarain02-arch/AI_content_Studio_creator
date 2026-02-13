# AI Content Creator Studio - Customization Guide

This guide shows you how to customize the AI Content Creator Studio to fit your needs.

## 🎨 Customizing Colors and UI

Edit `config.py` to change the application appearance:

```python
# UI Colors
PRIMARY_COLOR = "#FF6B6B"        # Main accent color
SECONDARY_COLOR = "#4ECDC4"     # Secondary accent color
SUCCESS_COLOR = "#45B7D1"       # Success messages
WARNING_COLOR = "#FFA07A"       # Warning messages
ERROR_COLOR = "#FF6B6B"         # Error messages
```

### Popular Color Schemes

**Professional Blue:**
```python
PRIMARY_COLOR = "#0066CC"
SECONDARY_COLOR = "#00A3FF"
SUCCESS_COLOR = "#00CC99"
```

**Modern Green:**
```python
PRIMARY_COLOR = "#10B981"
SECONDARY_COLOR = "#059669"
SUCCESS_COLOR = "#6EE7B7"
```

**Dark Purple:**
```python
PRIMARY_COLOR = "#8B5CF6"
SECONDARY_COLOR = "#6D28D9"
SUCCESS_COLOR = "#A78BFA"
```

## 📝 Adding New Content Types

### Step 1: Add to CONTENT_TYPES in `config.py`

```python
CONTENT_TYPES = {
    "📝 Blog Post": "blog_post",
    "💼 LinkedIn Post": "linkedin_post",
    "📸 Instagram Caption": "instagram_caption",
    "🎬 YouTube Description": "youtube_description",
    "✉️ Email Newsletter": "email_newsletter",  # NEW
}
```

### Step 2: Set Default Word Limits

```python
DEFAULT_WORD_LIMIT = {
    "blog_post": 800,
    "linkedin_post": 150,
    "instagram_caption": 150,
    "youtube_description": 500,
    "email_newsletter": 400,  # NEW
}

MIN_WORD_LIMIT = {
    # ... existing entries ...
    "email_newsletter": 100,  # NEW
}

MAX_WORD_LIMIT = {
    # ... existing entries ...
    "email_newsletter": 1000,  # NEW
}
```

### Step 3: Add Placeholder Content

```python
PLACEHOLDER_CONTENT = {
    # ... existing entries ...
    "email_newsletter": "Your email newsletter content will appear here...",  # NEW
}
```

### Step 4: Add System Prompt

```python
SYSTEM_PROMPTS = {
    # ... existing entries ...
    "email_newsletter": """You are an expert at writing email newsletters.
Create engaging newsletters that drive engagement and conversions.""",  # NEW
}
```

### Step 5: Add Generation Function

In `utils/content_generator.py`, add:

```python
def create_email_newsletter_prompt(topic: str, tone: str, word_limit: int, audience: str) -> str:
    """Create a prompt for email newsletter generation"""
    return f"""
    Create a {tone.lower()} email newsletter about '{topic}' for {audience}.
    
    Requirements:
    - Target word count: around {word_limit} words
    - Tone: {tone}
    - Target audience: {audience}
    - Include subject line
    - Include engaging introduction
    - Include main content
    - Include clear call-to-action
    """
```

### Step 6: Update generate_content Function

In `utils/content_generator.py`, update the `generate_content()` function:

```python
elif content_type == "email_newsletter":
    user_prompt = create_email_newsletter_prompt(topic, tone, word_limit, audience)
```

## 🎯 Customizing Tone Options

Edit the `TONE_OPTIONS` in `config.py`:

```python
# Current options
TONE_OPTIONS = [
    "Professional",
    "Casual",
    "Creative",
    "Formal",
]

# Add more options
TONE_OPTIONS = [
    "Professional",
    "Casual",
    "Creative",
    "Formal",
    "Humorous",      # NEW
    "Inspirational", # NEW
    "Technical",     # NEW
    "Conversational",# NEW
]
```

## 📐 Adjusting Word Limits

Modify default word limits for different content types:

```python
DEFAULT_WORD_LIMIT = {
    "blog_post": 1200,          # Increased from 800
    "linkedin_post": 200,       # Increased from 150
    "instagram_caption": 100,   # Decreased from 150
    "youtube_description": 750, # Increased from 500
}
```

## 🎯 Customizing the Home Page

### Change Application Title
In `app.py`, modify the Streamlit configuration:

```python
st.set_page_config(
    page_title="My Content Studio",  # Changed
    page_icon="✍️",                  # Changed
    layout="wide",
)
```

### Change Header Text
In `app.py`, modify the header display:

```python
st.markdown("""
    <div class="header-title">
        ✍️ My Awesome Content Creator
    </div>
""", unsafe_allow_html=True)
```

## 🔧 Advanced Customization

### Modifying CSS Styling

In `app.py`, edit the CSS section to change button styles, colors, spacing, etc.:

```python
st.markdown("""
    <style>
    .stButton button {
        background: linear-gradient(135deg, #YOUR_COLOR_1 0%, #YOUR_COLOR_2 100%);
        color: white;
        font-weight: 600;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        width: 100%;
    }
    </style>
""", unsafe_allow_html=True)
```

### Adding New Input Fields

To add additional parameters, edit `get_input_parameters()` in `app.py`:

```python
def get_input_parameters(content_type: str) -> dict:
    # ... existing code ...
    
    # Add new field
    language = st.selectbox(
        "🌐 Language",
        options=["English", "Spanish", "French", "German"],
    )
    
    return {
        "topic": topic,
        "tone": tone,
        "word_limit": word_limit,
        "audience": audience,
        "language": language,  # NEW
    }
```

## 🚀 Performance Optimization

### Increase Caching
Add caching for expensive operations in `content_generator.py`:

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def get_word_count(text: str) -> int:
    """Cached word count calculation"""
    # ... existing code ...
```

### Optimize Image Loading
If adding images, use Streamlit's caching:

```python
@st.cache_data
def load_image(image_path):
    return Image.open(image_path)
```

## 📧 Environment Variables

Create a `.env` file for sensitive configuration:

```
# API Configuration (for future use)
API_KEY=your_api_key_here
API_URL=https://api.example.com

# App Configuration
DEBUG_MODE=False
LOG_LEVEL=INFO
```

Load in Python:
```python
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("API_KEY")
```

## 🎨 Theme Presets

### Dark Mode
Create a `.streamlit/config.toml` file:

```toml
[theme]
primaryColor="#FF6B6B"
backgroundColor="#0F0F0F"
secondaryBackgroundColor="#1F1F1F"
textColor="#FFFFFF"
font="sans serif"
```

### Light Mode
```toml
[theme]
primaryColor="#FF6B6B"
backgroundColor="#FFFFFF"
secondaryBackgroundColor="#F0F2F6"
textColor="#262730"
font="sans serif"
```

## 📋 Validation Rules

Customize input validation in `utils/content_generator.py`:

```python
def validate_input(topic: str, tone: str, word_limit: int, audience: str, content_type: str):
    # Make validation rules stricter
    if len(topic) < 5:  # Changed from 3
        return False, "Topic must be at least 5 characters."
    
    # Add custom validation
    if any(char.isdigit() for char in topic):
        return False, "Topic should not contain numbers."
    
    return True, None
```

## 🔗 Adding External Links

In the sidebar, add links to resources:

```python
with st.sidebar:
    st.markdown("### 📚 Resources")
    st.markdown("[Documentation](https://docs.example.com)")
    st.markdown("[Help & Support](https://support.example.com)")
```

## 💾 Export Formats

Add export functionality by modifying `app.py`:

```python
# Add download button
if generated_content:
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.download_button(
            label="📥 Download as TXT",
            data=generated_content,
            file_name="content.txt",
            mime="text/plain"
        )
    
    with col2:
        # Add HTML export
        html_content = f"<html><body>{generated_content}</body></html>"
        st.download_button(
            label="📥 Download as HTML",
            data=html_content,
            file_name="content.html",
            mime="text/html"
        )
```

## 📊 Analytics Integration

Track usage by adding analytics:

```python
import json
from datetime import datetime

def log_usage(content_type, topic, success):
    """Log content generation usage"""
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "content_type": content_type,
        "topic": topic,
        "success": success
    }
    
    with open("usage_log.json", "a") as f:
        f.write(json.dumps(log_entry) + "\n")
```

## 🔐 Security Enhancements

### Add Rate Limiting
```python
from datetime import datetime, timedelta

# Track user requests
if 'last_request' not in st.session_state:
    st.session_state.last_request = None

if st.session_state.last_request:
    elapsed = datetime.now() - st.session_state.last_request
    if elapsed < timedelta(seconds=2):
        st.warning("Please wait a moment before generating again.")
        st.stop()

st.session_state.last_request = datetime.now()
```

## 🧪 Testing Your Changes

After making changes:

1. Run the app: `streamlit run app.py`
2. Test all content types
3. Verify input validation
4. Check UI appearance
5. Test copy-to-clipboard functionality

## 📚 Further Customization Resources

- [Streamlit Documentation](https://docs.streamlit.io)
- [CSS Reference](https://www.w3schools.com/css/)
- [Python Decorators](https://www.python.org/dev/peps/pep-0318/)
- [Streamlit Components](https://docs.streamlit.io/library/components)

---

**Need Help?** Check the main README.md or review the code comments for additional guidance.
