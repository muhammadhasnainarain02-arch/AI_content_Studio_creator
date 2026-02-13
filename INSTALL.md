# 🚀 Installation & Setup Guide

## Prerequisites

Before installing the AI Content Creator Studio, ensure you have the following:

- **Python 3.8 or higher** - [Download Python](https://www.python.org/downloads/)
- **pip** (comes with Python)
- A text editor or IDE (VS Code recommended)
- Command line/Terminal access

## Step-by-Step Installation

### Option 1: Quick Start (Recommended)

1. **Navigate to the project directory:**
   ```bash
   cd AI_Content_creator_Studio
   ```

2. **Run the quick start script:**
   ```bash
   python quickstart.py
   ```

   This will:
   - ✅ Check Python version
   - ✅ Verify project structure
   - ✅ Install dependencies
   - ✅ Optionally start the app

### Option 2: Manual Installation

1. **Navigate to the project directory:**
   ```bash
   cd AI_Content_creator_Studio
   ```

2. **Create a virtual environment (recommended):**
   
   **On Windows:**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
   
   **On macOS/Linux:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation:**
   ```bash
   streamlit --version
   ```

5. **Run the application:**
   ```bash
   streamlit run app.py
   ```

## Running the Application

### Basic Run
```bash
streamlit run app.py
```

### With Custom Host/Port
```bash
streamlit run app.py --server.port 8502
```

### In Development Mode
```bash
streamlit run app.py --logger.level=debug
```

## Troubleshooting

### Issue: Python not found
**Solution:**
- Ensure Python is installed and added to PATH
- Try `python3` instead of `python`
- Verify: `python --version`

### Issue: Streamlit not found
**Solution:**
```bash
pip install streamlit
```

### Issue: Import errors
**Solution:**
- Activate virtual environment if using one
- Reinstall requirements: `pip install -r requirements.txt --force-reinstall`

### Issue: Port already in use
**Solution:**
```bash
streamlit run app.py --server.port 8502
```

### Issue: Permissions denied on macOS/Linux
**Solution:**
```bash
chmod +x quickstart.py
python quickstart.py
```

## Virtual Environment (Recommended)

### Why use a virtual environment?
- Isolates project dependencies
- Prevents conflicts with other projects
- Makes project portable

### Creating and Using Virtual Environment

**Windows:**
```bash
# Create
python -m venv venv

# Activate
venv\Scripts\activate

# Deactivate
deactivate
```

**macOS/Linux:**
```bash
# Create
python3 -m venv venv

# Activate
source venv/bin/activate

# Deactivate
deactivate
```

## Project Dependencies

The project uses the following key dependencies:

- **Streamlit 1.28.1** - Web framework for the UI
- **python-dotenv 1.0.0** - Environment variable management

Install specific versions if needed:
```bash
pip install streamlit==1.28.1
pip install python-dotenv==1.0.0
```

## Project Structure

```
AI_Content_creator_Studio/
├── app.py                      # Main Streamlit application
├── config.py                   # Configuration and constants
├── quickstart.py              # Quick start setup script
├── utils/
│   ├── __init__.py            # Package initializer
│   └── content_generator.py    # Content generation functions
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── INSTALL.md                  # This file
└── .gitignore                  # Git ignore rules
```

## First Run Checklist

- [ ] Python installed (3.8+)
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Streamlit version verified (`streamlit --version`)
- [ ] All project files present
- [ ] App runs without errors (`streamlit run app.py`)
- [ ] Browser opens to http://localhost:8501

## Next Steps

After successful installation:

1. **Open the application** in your browser (usually automatic)
2. **Try generating content** using the sidebar menu
3. **Customize settings** in `config.py` if needed
4. **Read README.md** for detailed usage instructions

## Getting Help

### Common Resources
- [Streamlit Documentation](https://docs.streamlit.io)
- [Python Official Documentation](https://docs.python.org/3/)
- [GitHub Issues](https://github.com)

### Tips
- Keep your terminal window open while using the app
- Refresh browser if something looks wrong
- Use `Ctrl+C` in terminal to stop the app

## Performance Tips

- Install latest version of Python
- Use a virtual environment to keep dependencies clean
- On slower machines, increase Streamlit timeout:
  ```bash
  streamlit run app.py --client.toolbarMode=minimal
  ```

## Security Notes

- The application does not store any generated content
- All processing is local on your machine
- No data is sent to external servers
- Consider this when using sensitive information

## Advanced Configuration

### Custom Configuration
Edit `config.py` to customize:
- Tone options
- Word limits
- UI colors
- Content generation settings

### Environment Variables
Create a `.env` file for sensitive data (not included in repo):
```
API_KEY=your_key_here
```

## Uninstalling

To remove the application and its dependencies:

```bash
# Deactivate virtual environment
deactivate

# Remove virtual environment folder
# Windows: rmdir /s venv
# macOS/Linux: rm -rf venv

# Or delete the entire project folder
```

## Support

For issues or questions:
1. Check this installation guide
2. Review the troubleshooting section
3. Check project README.md
4. Verify all dependencies are installed

---

**Happy Content Creation! 🚀**
