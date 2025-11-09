# 🚀 cPanel Quick Start Guide

## Quick Answer: YES, you can run this on cPanel!

Your `server_standalone.py` is perfect for cPanel because:
- ✅ No MongoDB required (uses JSON file storage)
- ✅ Already has FastAPI setup
- ✅ Compatible with Passenger WSGI

---

## 5-Minute Setup

### 1️⃣ Fill in cPanel Form (from your screenshot):

```
Python version: 3.11.10
Application root: /home/yourusername/react-builder/backend
Application URL: yourdomain.com/api  (or subdomain)
Application startup file: passenger_wsgi.py
Application Entry point: app
```

### 2️⃣ Add Environment Variables:
Click "ADD VARIABLE" and add:
- `PYTHONPATH` = `/home/yourusername/react-builder/backend`

### 3️⃣ Upload These Files to Application Root:

**Required files:**
- ✅ `server_standalone.py` (your main app)
- ✅ `passenger_wsgi.py` (created for you - see below)
- ✅ `json_storage.py` (helper file)
- ✅ `port_utils.py` (helper file)  
- ✅ `netlify_deployer.py` (helper file)
- ✅ `requirements.txt` (dependencies)

**Create these directories:**
```bash
mkdir builds data
chmod 777 builds data
```

### 4️⃣ Install Dependencies:

After creating the app in cPanel, SSH and run:
```bash
cd /home/yourusername/react-builder/backend
source /home/yourusername/virtualenv/react-builder/backend/3.11/bin/activate
pip install -r requirements.txt
```

### 5️⃣ Test:
```bash
curl https://yourdomain.com/api/
```

---

## The passenger_wsgi.py File

**Create this file in your backend directory:**

```python
"""
Passenger WSGI file for cPanel deployment
"""
import sys
import os
from pathlib import Path

# Add the application directory to Python path
application_path = Path(__file__).parent
sys.path.insert(0, str(application_path))

# Set environment variables
os.environ.setdefault('PYTHONUNBUFFERED', '1')

# Import the FastAPI app from server_standalone
from server_standalone import app

# Passenger expects 'application' variable
application = app
```

**✅ This file is already created for you at `/app/backend/passenger_wsgi.py`**

---

## Important Notes

### ⚠️ Node.js Requirement
Your app builds React projects, so you need:
- Node.js 16+ installed on server
- Yarn package manager
- Check with: `node --version` and `yarn --version`

### ⚠️ Resource Warning  
Building React projects is CPU/RAM intensive. Consider:
- VPS hosting (better than shared)
- Monitor build process timeout limits
- Shared hosting may struggle with large builds

### ⚠️ File Permissions
```bash
chmod 755 /home/yourusername/react-builder/backend
chmod 777 /home/yourusername/react-builder/backend/builds
chmod 777 /home/yourusername/react-builder/backend/data
```

---

## Files to Upload

**From your current `/app/backend/` directory, upload:**

1. `server_standalone.py` - Main application ✅
2. `passenger_wsgi.py` - WSGI entry point ✅ (just created)
3. `json_storage.py` - Storage handler ✅
4. `port_utils.py` - Port utilities ✅
5. `netlify_deployer.py` - Deployment handler ✅
6. `requirements.txt` - Python dependencies ✅

**Don't upload:**
- `server.py` (MongoDB version - not needed)
- `__pycache__/` folders
- `builds/` folder (will be created automatically)
- `data/` folder (will be created automatically)

---

## Differences from Current Setup

Your app currently runs with:
- Uvicorn directly: `uvicorn.run(app, host="127.0.0.1", port=port)`
- Supervisor process manager
- Auto port selection

On cPanel it will run with:
- Passenger WSGI (Apache/Nginx integration)
- No need for supervisor
- Port handled by cPanel automatically
- The `if __name__ == "__main__"` block won't execute (that's fine!)

---

## Testing Your Deployment

### Test 1: API Health
```bash
curl https://yourdomain.com/api/
```
Expected: `{"message": "React Static Site Builder API"}`

### Test 2: List Builds
```bash
curl https://yourdomain.com/api/builds
```
Expected: `[]` (empty array initially)

### Test 3: Upload Test
Use Postman or curl to test file upload endpoint

---

## Troubleshooting

### ❌ "Application failed to start"
- Check cPanel application logs
- Verify all files are uploaded
- Check Python version (3.9+ required)

### ❌ "Module not found" 
```bash
source /path/to/virtualenv/bin/activate
pip install -r requirements.txt
```

### ❌ "Permission denied"
```bash
chmod -R 755 /home/yourusername/react-builder
chmod 777 /home/yourusername/react-builder/backend/builds
chmod 777 /home/yourusername/react-builder/backend/data
```

### ❌ "yarn: command not found" when building
- Install Node.js via cPanel Node.js selector
- Install Yarn: `npm install -g yarn`
- Add to PATH environment variable

---

## What About the Frontend?

The React frontend can be deployed separately:

1. **Build the frontend locally:**
   ```bash
   cd /app/frontend
   yarn install
   yarn build
   ```

2. **Upload the `build/` folder** to cPanel public_html

3. **Configure API URL** in frontend to point to your cPanel API:
   - Update `.env` or config to use `https://yourdomain.com/api`

---

## Summary

✅ **Yes, your app can run on cPanel**  
✅ **No MongoDB needed** (JSON storage already implemented)  
✅ **passenger_wsgi.py** is the key file (already created for you)  
✅ **Upload 6 files** + install dependencies  
⚠️ **Need Node.js/Yarn** for React building  
⚠️ **VPS recommended** over shared hosting for better performance

---

## Need More Details?

See the full guide: `/app/CPANEL_DEPLOYMENT_GUIDE.md`

It includes:
- Detailed step-by-step instructions
- Troubleshooting section
- Production checklist
- Alternative deployment options
- Common issues and solutions
