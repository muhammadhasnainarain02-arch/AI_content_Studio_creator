# AI Content Creator Studio - Architecture & Flow Diagram

## 🏗️ Application Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    USER INTERFACE LAYER                         │
│                      (Streamlit - app.py)                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌─────────────┐  ┌──────────────┐  ┌──────────────────────┐   │
│  │  Header &   │  │   Sidebar    │  │   Input Form         │   │
│  │  Branding   │  │   Navigation │  │   - Topic            │   │
│  │             │  │   - Blog     │  │   - Tone             │   │
│  │             │  │   - LinkedIn │  │   - Word Limit       │   │
│  │             │  │   - Instagram│  │   - Audience         │   │
│  │             │  │   - YouTube  │  │                      │   │
│  └─────────────┘  └──────────────┘  └──────────────────────┘   │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │            Content Display Section                       │  │
│  │  ┌──────────────────────────────────────────────────┐   │  │
│  │  │         Generated Content Box                    │   │  │
│  │  │  ┌────────────────────────────────────────────┐  │   │  │
│  │  │  │ [Content Output]                           │  │   │  │
│  │  │  └────────────────────────────────────────────┘  │   │  │
│  │  └──────────────────────────────────────────────────┘   │  │
│  │                                                          │  │
│  │  ┌────────────────────────────────────────────────────┐ │  │
│  │  │  Statistics Dashboard                             │ │  │
│  │  │  [Words] [Chars] [Util%] [Read Time]             │ │  │
│  │  └────────────────────────────────────────────────────┘ │  │
│  │                                                          │  │
│  │  ┌────────────────────────────────────────────────────┐ │  │
│  │  │  Export Options                                    │ │  │
│  │  │  [Copy] [Regenerate] [Clear]                      │ │  │
│  │  └────────────────────────────────────────────────────┘ │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                  CONFIGURATION LAYER                            │
│                    (config.py)                                  │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────┐  │
│  │ Content Types    │  │ Tone Options     │  │ Word Limits  │  │
│  │ - Blog Post      │  │ - Professional   │  │ - Min/Max    │  │
│  │ - LinkedIn Post  │  │ - Casual         │  │ - Default    │  │
│  │ - Instagram Cap  │  │ - Creative       │  │              │  │
│  │ - YouTube Desc   │  │ - Formal         │  │              │  │
│  └──────────────────┘  └──────────────────┘  └──────────────┘  │
│                                                                   │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────┐  │
│  │ System Prompts   │  │ UI Colors        │  │ Features     │  │
│  │ - Blog template  │  │ - Primary color  │  │ - Clipboard  │  │
│  │ - LinkedIn temp  │  │ - Secondary      │  │ - Word count │  │
│  │ - Instagram temp │  │ - Success color  │  │ - Time calc  │  │
│  │ - YouTube temp   │  │ - Error color    │  │              │  │
│  └──────────────────┘  └──────────────────┘  └──────────────┘  │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                  BUSINESS LOGIC LAYER                           │
│              (utils/content_generator.py)                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │            INPUT VALIDATION                             │  │
│  │  ✓ Check topic (3-200 chars)                           │  │
│  │  ✓ Check tone (must select)                            │  │
│  │  ✓ Check word limit (min/max)                          │  │
│  │  ✓ Check audience (3-100 chars)                        │  │
│  │  ✓ Return errors or valid signal                       │  │
│  └──────────────────────────────────────────────────────────┘  │
│                              ↓                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │          CONTENT GENERATION                             │  │
│  │  1. Get system prompt from config                       │  │
│  │  2. Build user prompt based on inputs                   │  │
│  │  3. Generate content using AI logic                     │  │
│  │  4. Format and return output                            │  │
│  └──────────────────────────────────────────────────────────┘  │
│                              ↓                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │      CONTENT PROCESSING & STATISTICS                    │  │
│  │  • Word count calculation                               │  │
│  │  • Character count                                      │  │
│  │  • Utilization percentage                               │  │
│  │  • Reading time estimation                              │  │
│  │  • Content formatting                                   │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                    DATA FLOW                                    │
│        Session State ← → User Inputs ← → Generated Content      │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📊 Data Flow Diagram

```
User Input
    │
    ↓
┌────────────────────────────────────┐
│  Collect Parameters                │
│  • Topic                           │
│  • Tone                            │
│  • Word Limit                      │
│  • Audience                        │
└────────────────────────────────────┘
    │
    ↓
┌────────────────────────────────────┐
│  Validate Input                    │
│  ✓ Check constraints               │
│  ✓ Check ranges                    │
│  ✓ Check formats                   │
└────────────────────────────────────┘
    │
    ├─→ Invalid? → Show Error Message → Stop
    │
    ↓ Valid
┌────────────────────────────────────┐
│  Generate Content                  │
│  1. Select prompt template         │
│  2. Build full prompt              │
│  3. Call generation logic          │
│  4. Get output                     │
└────────────────────────────────────┘
    │
    ↓
┌────────────────────────────────────┐
│  Calculate Statistics              │
│  • Word count                      │
│  • Character count                 │
│  • Percentage of limit             │
│  • Reading time                    │
└────────────────────────────────────┘
    │
    ↓
┌────────────────────────────────────┐
│  Display Results                   │
│  • Content box                     │
│  • Statistics cards                │
│  • Export buttons                  │
│  • Success message                 │
└────────────────────────────────────┘
    │
    ↓
User Exports or Regenerates
```

---

## 🔄 Component Interaction Flow

```
┌─────────────────────────────────────────────────────────────┐
│                         STREAMLIT APP                       │
│                        (app.py)                             │
└─────────────────────────────────────────────────────────────┘
  │
  ├─→ st.set_page_config() → Page setup
  │
  ├─→ Custom CSS Styling → UI appearance
  │
  ├─→ Session State Management
  │   ├─→ generated_content
  │   ├─→ content_type
  │   ├─→ generation_time
  │   └─→ show_success
  │
  ├─→ Sidebar Navigation
  │   └─→ CONTENT_TYPES from config.py
  │       ├─→ 📝 Blog Post
  │       ├─→ 💼 LinkedIn Post
  │       ├─→ 📸 Instagram Caption
  │       └─→ 🎬 YouTube Description
  │
  ├─→ Input Form (get_input_parameters)
  │   ├─→ Topic input
  │   ├─→ Tone selector
  │   ├─→ Word limit number
  │   └─→ Audience input
  │
  ├─→ Generate Button → validate_input()
  │   │
  │   ├─→ If Invalid → Show Error
  │   │
  │   └─→ If Valid → generate_content()
  │       │
  │       ├─→ Build prompt
  │       ├─→ Generate output
  │       ├─→ Calculate stats
  │       └─→ Return content
  │
  ├─→ Display Results
  │   ├─→ Content box
  │   ├─→ Statistics display_content_stats()
  │   ├─→ Export buttons
  │   └─→ Copy to clipboard
  │
  └─→ Store in Session State for persistence

```

---

## 🎯 Function Call Chain

```
User Clicks "Generate"
         ↓
   app.py main()
         ↓
   validate_input()
   ├─→ Check topic length
   ├─→ Check tone selected
   ├─→ Check word limit range
   ├─→ Check audience
   └─→ Return (is_valid, error_msg)
         ↓
   [If Valid]
         ↓
   generate_content()
   ├─→ Validate again
   ├─→ Get system prompt from config
   ├─→ Create specific prompt builder:
   │  ├─→ create_blog_post_prompt()
   │  ├─→ create_linkedin_post_prompt()
   │  ├─→ create_instagram_caption_prompt()
   │  └─→ create_youtube_description_prompt()
   ├─→ Call generate_content_from_prompt()
   └─→ Return content
         ↓
   get_word_count()
   └─→ Split and count words
         ↓
   display_content_stats()
   ├─→ Calculate metrics
   ├─→ Display cards
   └─→ Show statistics
         ↓
   Display Results to User
```

---

## 📁 File Dependencies

```
app.py
├─→ imports config.py
│   ├─→ CONTENT_TYPES
│   ├─→ TONE_OPTIONS
│   ├─→ DEFAULT_WORD_LIMIT
│   ├─→ MIN_WORD_LIMIT
│   └─→ MAX_WORD_LIMIT
│
├─→ imports utils/__init__.py
│   └─→ imports utils/content_generator.py
│       ├─→ generate_content()
│       ├─→ validate_input()
│       ├─→ get_word_count()
│       └─→ estimate_generation_time()
│
└─→ imports streamlit
    ├─→ st.set_page_config()
    ├─→ st.markdown()
    ├─→ st.text_input()
    ├─→ st.selectbox()
    ├─→ st.number_input()
    ├─→ st.button()
    ├─→ st.metric()
    ├─→ st.error()
    ├─→ st.success()
    ├─→ st.spinner()
    └─→ st.divider()

utils/content_generator.py
├─→ imports config.py
│   ├─→ SYSTEM_PROMPTS
│   ├─→ MIN_WORD_LIMIT
│   └─→ MAX_WORD_LIMIT
│
└─→ imports standard library
    ├─→ re (regex)
    ├─→ time
    └─→ typing
```

---

## 🔐 Error Handling Flow

```
┌─────────────────────────────────────┐
│      User Submits Form              │
└─────────────────────────────────────┘
           ↓
┌─────────────────────────────────────┐
│    Validation Check Point           │
└─────────────────────────────────────┘
    ↓ ✓ Pass ↓ ✗ Fail
    │        │
    │        └─→ ❌ Show Error Message
    │            ├─→ "Topic cannot be empty"
    │            ├─→ "Topic too long"
    │            ├─→ "Word limit too low/high"
    │            └─→ "Audience required"
    │
    ↓
┌─────────────────────────────────────┐
│    Content Generation Try Block     │
└─────────────────────────────────────┘
    ↓ ✓ Success ↓ ✗ Error
    │           │
    │           └─→ ❌ Catch Exception
    │               └─→ Show Error Message
    │
    ↓
┌─────────────────────────────────────┐
│    Display Results                  │
│    ✅ Success Message               │
│    Content Box                      │
│    Statistics                       │
│    Export Options                   │
└─────────────────────────────────────┘
```

---

## 📊 Configuration Hierarchy

```
config.py (Centralized Configuration)
│
├─→ CONTENT_TYPES Dict
│   ├─→ "📝 Blog Post" → "blog_post"
│   ├─→ "💼 LinkedIn Post" → "linkedin_post"
│   ├─→ "📸 Instagram Caption" → "instagram_caption"
│   └─→ "🎬 YouTube Description" → "youtube_description"
│
├─→ TONE_OPTIONS List
│   ├─→ "Professional"
│   ├─→ "Casual"
│   ├─→ "Creative"
│   └─→ "Formal"
│
├─→ DEFAULT_WORD_LIMIT Dict
│   ├─→ "blog_post": 800
│   ├─→ "linkedin_post": 150
│   ├─→ "instagram_caption": 150
│   └─→ "youtube_description": 500
│
├─→ MIN_WORD_LIMIT Dict
│   └─→ [minimum values for each type]
│
├─→ MAX_WORD_LIMIT Dict
│   └─→ [maximum values for each type]
│
├─→ UI Colors
│   ├─→ PRIMARY_COLOR
│   ├─→ SECONDARY_COLOR
│   ├─→ SUCCESS_COLOR
│   ├─→ WARNING_COLOR
│   └─→ ERROR_COLOR
│
└─→ SYSTEM_PROMPTS Dict
    ├─→ "blog_post"
    ├─→ "linkedin_post"
    ├─→ "instagram_caption"
    └─→ "youtube_description"
```

---

## 🎨 UI Component Hierarchy

```
Streamlit App
│
├─→ Page Configuration
│   ├─→ Title: "AI Content Creator Studio"
│   ├─→ Icon: "🤖"
│   ├─→ Layout: "wide"
│   └─→ Sidebar: "expanded"
│
├─→ Custom CSS Styling
│   ├─→ Header styles
│   ├─→ Button styles
│   ├─→ Input styles
│   ├─→ Card styles
│   └─→ Message styles
│
├─→ Header Section
│   ├─→ Main Title
│   ├─→ Subtitle
│   └─→ Divider
│
├─→ Sidebar
│   ├─→ Navigation Menu
│   │   ├─→ 📝 Blog Post
│   │   ├─→ 💼 LinkedIn Post
│   │   ├─→ 📸 Instagram Caption
│   │   └─→ 🎬 YouTube Description
│   │
│   ├─→ About Section
│   ├─→ Features List
│   └─→ Footer
│
├─→ Main Content Area
│   │
│   ├─→ Input Form Section
│   │   ├─→ Topic Input
│   │   ├─→ Tone Selector
│   │   ├─→ Word Limit Number
│   │   └─→ Audience Input
│   │
│   ├─→ Generate Button
│   │
│   ├─→ Results Section (if generated)
│   │   ├─→ Success Message
│   │   ├─→ Content Display Box
│   │   ├─→ Statistics Metrics
│   │   │   ├─→ Word Count Card
│   │   │   ├─→ Character Count Card
│   │   │   ├─→ Utilization Card
│   │   │   └─→ Reading Time Card
│   │   │
│   │   └─→ Export Options
│   │       ├─→ Copy Button
│   │       ├─→ Regenerate Button
│   │       └─→ Clear Button
│   │
│   └─→ Footer
│       ├─→ Privacy Notice
│       └─→ Version Info
│
└─→ Session State Management
    ├─→ Generated Content Storage
    ├─→ Content Type Tracking
    ├─→ Generation Time
    └─→ Success Indicator
```

---

## 🔄 State Management

```
Session State
│
├─→ generated_content
│   ├─→ Stores: Generated text output
│   ├─→ Type: String
│   ├─→ Updated: After successful generation
│   └─→ Used: Display, statistics, export
│
├─→ content_type
│   ├─→ Stores: Selected content type ID
│   ├─→ Type: String
│   ├─→ Options: "blog_post", "linkedin_post", etc.
│   └─→ Used: Determine word limits, prompts
│
├─→ generation_time
│   ├─→ Stores: Time taken to generate (seconds)
│   ├─→ Type: Float
│   ├─→ Updated: After generation
│   └─→ Used: Display in success message
│
└─→ show_success
    ├─→ Stores: Boolean success indicator
    ├─→ Type: Boolean
    ├─→ Updated: After generation
    └─→ Used: Show/hide success message
```

---

## 📈 Performance Considerations

```
Input Validation
├─→ O(n) - Linear time for string checking
└─→ Fast: < 1ms

Content Generation
├─→ O(1) - Template-based generation
└─→ ~1-3 seconds (simulated)

Word Count
├─→ O(n) - Linear scan
└─→ Very fast: < 1ms

Statistics Calculation
├─→ O(n) - Linear scanning
└─→ Very fast: < 1ms

Rendering (Streamlit)
├─→ Depends on content size
└─→ Fast: < 500ms for normal content

Overall Performance
├─→ Fast UI responsiveness
├─→ Efficient data structures
└─→ Minimal re-rendering
```

---

## 🎯 Extension Points

```
Easy to Extend:
│
├─→ Add Content Type
│   ├─→ Add to CONTENT_TYPES in config.py
│   ├─→ Add word limits
│   ├─→ Create prompt builder function
│   └─→ Update generate_content() function
│
├─→ Add Tone
│   ├─→ Add to TONE_OPTIONS in config.py
│   └─→ Adjust system prompts if needed
│
├─→ Customize UI
│   ├─→ Edit CSS in app.py
│   ├─→ Edit colors in config.py
│   └─→ Add new components in app.py
│
├─→ Add Features
│   ├─→ Add functions to content_generator.py
│   ├─→ Add UI components in app.py
│   └─→ Add configuration in config.py
│
└─→ Integrate APIs
    ├─→ Replace placeholder generation
    ├─→ Call external API in generate_content()
    └─→ Handle API responses
```

---

**This architecture ensures:**
✅ Clean separation of concerns
✅ Easy maintenance and debugging
✅ Scalable design
✅ Extensible functionality
✅ Professional code organization
