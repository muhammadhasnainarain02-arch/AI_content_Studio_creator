"""
Configuration file for AI Content Creator Studio
Contains all constants and configuration settings
"""

# Content Types
CONTENT_TYPES = {
    "📝 Blog Post": "blog_post",
    "💼 LinkedIn Post": "linkedin_post",
    "📸 Instagram Caption": "instagram_caption",
    "🎬 YouTube Description": "youtube_description",
}

# Tone Options
TONE_OPTIONS = [
    "Professional",
    "Casual",
    "Creative",
    "Formal",
]

# Default Values
DEFAULT_WORD_LIMIT = {
    "blog_post": 800,
    "linkedin_post": 150,
    "instagram_caption": 150,
    "youtube_description": 500,
}

MIN_WORD_LIMIT = {
    "blog_post": 100,
    "linkedin_post": 50,
    "instagram_caption": 50,
    "youtube_description": 100,
}

MAX_WORD_LIMIT = {
    "blog_post": 2000,
    "linkedin_post": 300,
    "instagram_caption": 300,
    "youtube_description": 2000,
}

# UI Colors
PRIMARY_COLOR = "#FF6B6B"
SECONDARY_COLOR = "#4ECDC4"
SUCCESS_COLOR = "#45B7D1"
WARNING_COLOR = "#FFA07A"
ERROR_COLOR = "#FF6B6B"

# App Metadata
APP_TITLE = "AI Content Creator Studio"
APP_DESCRIPTION = "Generate high-quality content across multiple platforms"
APP_VERSION = "1.0.0"

# Content Generation Settings
PLACEHOLDER_CONTENT = {
    "blog_post": "Your blog post content will appear here...",
    "linkedin_post": "Your LinkedIn post content will appear here...",
    "instagram_caption": "Your Instagram caption will appear here...",
    "youtube_description": "Your YouTube description will appear here...",
}

# Prompts for content generation
SYSTEM_PROMPTS = {
    "blog_post": """You are an expert content writer specializing in blog posts. 
Create engaging, well-structured blog posts that are informative and reader-friendly.
Include introduction, main points, and conclusion.""",
    
    "linkedin_post": """You are an expert at writing LinkedIn posts that engage professionals.
Create concise, impactful posts that encourage engagement and discussion.""",
    
    "instagram_caption": """You are an expert at writing Instagram captions that drive engagement.
Create catchy, trendy captions that resonate with the audience.""",
    
    "youtube_description": """You are an expert at writing YouTube descriptions that improve discoverability.
Create informative descriptions with relevant keywords and clear call-to-actions.""",
}

# Feature Flags
ENABLE_CLIPBOARD = True
SHOW_WORD_COUNT = True
SHOW_GENERATION_TIME = True
