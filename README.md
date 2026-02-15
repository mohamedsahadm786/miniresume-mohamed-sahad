# Mini Resume Collector API

A REST API built with FastAPI for managing candidate resumes and information.

---

## 📋 Project Information

**Developer:** Mohamed Sahad  
**Assignment:** TensorLogic.ai - Stage 2 Technical Assessment  
**Framework:** FastAPI  
**Python Version:** 3.11.9  
**Project Status:** 🚧 Initial Setup Complete

---

## 🎯 Project Objective

Build a REST API that allows:
1. Uploading candidate resumes (PDF/DOC/DOCX)
2. Storing candidate metadata in memory
3. Filtering candidates by skills, experience, and graduation year
4. Managing candidate records (create, read, delete)

---

## 🔧 Technology Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.11.9 | Programming language |
| FastAPI | 0.115.0 | Web framework for building APIs |
| Pydantic | 2.9.0 | Data validation and settings management |
| Uvicorn | 0.30.0 | ASGI server for running FastAPI |
| python-multipart | 0.0.9 | File upload support |

---

## 📦 Installation & Setup

### Prerequisites

Before you begin, ensure you have:
- ✅ Python 3.11.9 (or 3.11.x) installed
- ✅ pip (Python package manager)
- ✅ Git installed
- ✅ VS Code or any code editor

### Step-by-Step Installation Guide (Windows)

#### **Step 1: Clone the Repository**
```bash
git clone https://github.com/mohamedsahadm786/miniresume-mohamed-sahad.git
cd miniresume-mohamed-sahad
```

---

#### **Step 2: Create Virtual Environment**

A virtual environment keeps your project dependencies isolated from other Python projects.
```bash
python -m venv venv # or py -3.11 -m venv venv 
```

**What this command does:**
- Creates a folder named `venv`
- Contains a fresh Python installation
- Includes pip for installing packages

**Verify creation:** You should see a `venv` folder in your project directory.

---

#### **Step 3: Activate Virtual Environment**

**For Windows Command Prompt:**
```bash
venv\Scripts\activate
```

**For Windows PowerShell:**
```bash
venv\Scripts\activate
```

**Success Indicator:** Your terminal prompt should now start with `(venv)`

**Example:**
```
(venv) PS C:\code_projects\Test\miniresume-mohamed-sahad>
```

**❗ Troubleshooting (PowerShell Only):**

If you encounter an execution policy error:
```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
Then activate again: `venv\Scripts\activate`

---

#### **Step 4: Verify Python Version**

Ensure you're using the correct Python version:
```bash
python --version
```

**Expected Output:** `Python 3.11.9` (or any 3.11.x version)

**If wrong version shows:**
```bash
# Deactivate current environment
deactivate

# Delete venv folder
# Then recreate with specific Python version
py -3.11 -m venv venv

# Activate again
venv\Scripts\activate
```

---

#### **Step 5: Upgrade pip (Optional but Recommended)**
```bash
python -m pip install --upgrade pip
```

This ensures you have the latest package installer.

---

#### **Step 6: Install Project Dependencies**

All required packages are listed in `requirements.txt`. Install them with:
```bash
pip install -r requirements.txt
```

**What gets installed:**

1. **FastAPI 0.115.0**
   - Modern web framework for building APIs
   - Built-in data validation
   - Automatic API documentation

2. **Uvicorn 0.30.0**
   - Lightning-fast ASGI server
   - Runs FastAPI applications
   - Supports hot-reload during development

3. **Pydantic 2.9.0**
   - Data validation using Python type hints
   - Automatic error messages
   - JSON schema generation

4. **python-multipart 0.0.9**
   - Handles file uploads
   - Processes form data
   - Required for resume file uploads

**Installation Progress:** You'll see download progress bars and installation messages.

---

#### **Step 7: Verify Installation**

Check that all packages were installed correctly:
```bash
pip list
```

**You should see (among other dependencies):**
```
fastapi          0.115.0
uvicorn          0.30.0
pydantic         2.9.0
python-multipart 0.0.9
```

**Alternative verification:**
```bash
pip show fastapi
pip show uvicorn
```

---

## 📁 Project Structure
```
miniresume-mohamed-sahad/
├── venv/                  # Virtual environment (excluded from Git)
├── .gitignore            # Git ignore rules
├── main.py               # FastAPI application (to be implemented)
├── README.md             # This documentation
└── requirements.txt      # Python dependencies
```

**File Descriptions:**

- **venv/**: Contains your isolated Python environment
  - ❌ Never commit this to Git
  - ✅ Already excluded via .gitignore

- **.gitignore**: Specifies files Git should ignore
  - Python cache files
  - Virtual environment
  - IDE configuration files

- **main.py**: Will contain the FastAPI application code
  - Currently empty (placeholder)
  - To be implemented in next phase

- **requirements.txt**: Lists all Python dependencies
  - Ensures consistent environment across machines
  - Used with `pip install -r requirements.txt`

- **README.md**: Project documentation
  - Setup instructions
  - Will be updated with API documentation

---

## ⚙️ Environment Configuration

### Virtual Environment Best Practices

**Always activate before working:**
```bash
venv\Scripts\activate
```

**Deactivate when done:**
```bash
deactivate
```

**Check if activated:**
- Look for `(venv)` at start of terminal prompt

**Recreate if corrupted:**
```bash
deactivate
rmdir /s venv
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

## 🔐 Security & Best Practices

### What NOT to Commit to Git

✅ **Already protected by .gitignore:**
- `venv/` - Virtual environment (large, machine-specific)
- `__pycache__/` - Python cache files
- `.env` - Environment variables (secrets)
- `.vscode/` - IDE settings

### What TO Commit

✅ **Essential project files:**
- `main.py` - Application code
- `requirements.txt` - Dependencies
- `README.md` - Documentation
- `.gitignore` - Git rules

---

## 🧪 Testing Your Setup

### Verify Everything Works

**1. Check Python is available:**
```bash
python --version
```

**2. Check pip works:**
```bash
pip --version
```

**3. List installed packages:**
```bash
pip list
```

**4. Check FastAPI is importable:**
```bash
python -c "import fastapi; print(fastapi.__version__)"
```

Expected output: `0.115.0`

**5. Check virtual environment is active:**
```bash
where python
```

Should show path inside your `venv` folder.

---

## 🚀 Next Steps

Once setup is complete:

1. ✅ **Implement API endpoints** in `main.py`
2. ✅ **Test endpoints** using Swagger UI
3. ✅ **Update README** with API documentation
4. ✅ **Deploy** (if needed)

---

## ❓ Common Setup Issues

### Issue 1: Virtual environment won't activate

**Problem:** PowerShell execution policy error

**Solution:**
```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

### Issue 2: Wrong Python version

**Problem:** `python --version` shows wrong version

**Solution:**
```bash
# Use specific Python version
py -3.11 -m venv venv
```

---

### Issue 3: pip install fails

**Problem:** Network errors or permission issues

**Solution:**
```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Try with --user flag if permission error
pip install --user -r requirements.txt
```

---

### Issue 4: Module not found after installation

**Problem:** Package installed but Python can't find it

**Solution:**
```bash
# Ensure virtual environment is activated
deactivate
venv\Scripts\activate

# Reinstall
pip install -r requirements.txt
```

---

## 📞 Support & Resources

**Official Documentation:**
- FastAPI: https://fastapi.tiangolo.com/
- Pydantic: https://docs.pydantic.dev/
- Python: https://docs.python.org/3.11/


---

## 📝 Development Guidelines

### Before Starting Development

- ✅ Virtual environment activated
- ✅ All dependencies installed
- ✅ Python 3.11.9 verified
- ✅ Git initialized

### During Development

- 💾 Save files frequently
- 🔄 Test changes immediately
- 📝 Write meaningful commit messages
- 🧹 Keep code clean and documented

---

**Setup Status:** ✅ Complete  
**Ready for:** Implementation Phase  
**Last Updated:** February 15, 2026