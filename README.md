# AI Content Creator Studio

A professional Streamlit application for generating high-quality content across multiple platforms including Blog Posts, LinkedIn Posts, Instagram Captions, and YouTube Video Descriptions.

## 🌟 Features

- **Multi-Platform Content Generation**
  - Blog Posts
  - LinkedIn Posts
  - Instagram Captions
  - YouTube Video Descriptions

- **Customizable Parameters**
  - Topic input
  - Tone selection (Professional, Casual, Creative, Formal)
  - Word limit control
  - Target audience specification

- **User-Friendly Interface**
  - Clean and attractive layout
  - Sidebar navigation menu
  - Modern UI design with icons and proper spacing
  - Copy-to-clipboard functionality
  - Real-time content generation

- **Robust Features**
  - Error handling and validation
  - Input validation
  - Responsive design
  - Professional typography

## 📋 Requirements

- Python 3.8 or higher
- pip (Python package manager)

## 🚀 Installation

1. **Clone or download the project**
   ```bash
   cd AI_Content_creator_Studio
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Usage

1. **Run the application**
   ```bash
   streamlit run app.py
   ```

2. **Access the application**
   - The application will automatically open in your default browser
   - If not, navigate to `http://localhost:8501`

3. **Generate Content**
   - Select content type from the sidebar menu
   - Fill in the required parameters (Topic, Tone, Word Limit, Target Audience)
   - Click "Generate Content" button
   - Copy the generated content using the "Copy to Clipboard" button

## 📁 Project Structure

```
AI_Content_creator_Studio/
├── app.py                      # Main Streamlit application
├── config.py                   # Configuration and constants
├── utils/
│   ├── __init__.py            # Package initializer
│   └── content_generator.py    # Content generation functions
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
└── .gitignore                  # Git ignore file
```

## ⚙️ Configuration

Edit `config.py` to customize:
- Default tone options
- Default word limits
- UI styling and colors
- Content generation parameters

## 🎨 UI Components

- **Header**: Professional title with description
- **Sidebar**: Navigation menu for content type selection
- **Input Section**: Topic, tone, word limit, and audience inputs
- **Output Section**: Generated content display with formatting
- **Actions**: Copy-to-clipboard button with visual feedback

## 🔧 Customization

### Adding New Content Types

1. Add a new function in `utils/content_generator.py`
2. Add the new type to the `CONTENT_TYPES` in `config.py`
3. Update the sidebar menu in `app.py`

### Modifying Prompts

Edit the prompt templates in `utils/content_generator.py` to customize content generation behavior.

## 📝 Example Inputs

### Blog Post
- Topic: "Artificial Intelligence in Healthcare"
- Tone: Professional
- Word Limit: 800
- Target Audience: Medical professionals

### LinkedIn Post
- Topic: "Remote Work Best Practices"
- Tone: Professional
- Word Limit: 150
- Target Audience: Business professionals

### Instagram Caption
- Topic: "Travel Photography Tips"
- Tone: Creative
- Word Limit: 150
- Target Audience: Photography enthusiasts

### YouTube Description
- Topic: "Python for Beginners"
- Tone: Casual
- Word Limit: 500
- Target Audience: Programming beginners

## 🐛 Troubleshooting

**Issue: Streamlit not found**
```bash
pip install streamlit
```

**Issue: Application won't start**
- Ensure you're in the correct directory
- Check if Python is properly installed
- Verify all dependencies are installed

**Issue: Copy button not working**
- This is a browser limitation; the button will show a success message when clicked

## 📄 License

This project is open source and available for educational and commercial use.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements.

## 📧 Support

For issues or questions, please create an issue in the project repository.

---

**Built with ❤️ using Streamlit**
