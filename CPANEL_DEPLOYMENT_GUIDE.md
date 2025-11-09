# cPanel Deployment Guide for React Static Site Builder

## Overview
This guide will help you deploy the `server_standalone.py` backend on cPanel hosting using Python Web Applications feature.

## Important Notes
- ⚠️ **Node.js Required**: The app builds React projects, so cPanel must have Node.js and Yarn installed
- ⚠️ **Git Required**: For cloning GitHub repositories
- ⚠️ **Resource Intensive**: Building React projects requires significant CPU/RAM
- ✅ **No MongoDB**: This standalone version uses JSON file storage

---

## Prerequisites

### 1. Check cPanel Capabilities
Your cPanel must have:
- Python 3.9+ support
- Node.js 16+ installed
- Yarn package manager
- Git
- Sufficient disk space (builds can be large)

### 2. Verify System Commands
SSH into your server and verify:
```bash
python3 --version   # Should be 3.9 or higher
node --version      # Should be 16+ 
yarn --version      # Should be installed
git --version       # Required for GitHub clones
```

---

## Step-by-Step Deployment

### Step 1: Upload Backend Files

1. **Create directory structure** on your server:
   ```
   /home/yourusername/react-builder/
   ├── backend/
   │   ├── server_standalone.py
   │   ├── json_storage.py
   │   ├── port_utils.py
   │   ├── netlify_deployer.py
   │   ├── requirements.txt
   │   ├── builds/          (will be created automatically)
   │   └── data/            (will be created automatically)
   ```

2. **Upload these files** from `/app/backend/`:
   - `server_standalone.py`
   - `json_storage.py`
   - `port_utils.py`
   - `netlify_deployer.py`
   - `requirements.txt`

### Step 2: Configure cPanel Python Application

Based on your screenshot, fill in these fields:

#### **Python version**
- Select: `3.11.10` (or highest available)

#### **Application root**
- Enter: `/home/yourusername/react-builder/backend`
- This is the physical directory where you uploaded the files

#### **Application URL**
- Enter: `yourdomain.com/api` (or subdomain like `api.yourdomain.com`)
- This is where your API will be accessible

#### **Application startup file**
- Enter: `passenger_wsgi.py`
- ⚠️ **You need to create this file** (see Step 3)

#### **Application Entry point**
- Enter: `app`
- This refers to the FastAPI `app` object in your code

#### **Environment variables** (Click "ADD VARIABLE")
Add these variables:

| Name | Value |
|------|-------|
| `PYTHONPATH` | `/home/yourusername/react-builder/backend` |
| `PATH` | `/home/yourusername/.local/bin:/usr/local/bin:/usr/bin:/bin` |

### Step 3: Create passenger_wsgi.py

Create a file called `passenger_wsgi.py` in your backend directory with this content:

```python
"""
Passenger WSGI file for cPanel deployment
This file is the entry point for the application
"""
import sys
import os
from pathlib import Path

# Add the application directory to Python path
application_path = Path(__file__).parent
sys.path.insert(0, str(application_path))

# Set environment variables if needed
os.environ.setdefault('PYTHONUNBUFFERED', '1')

# Import the FastAPI app
from server_standalone import app

# Passenger expects 'application' variable
application = app
```

### Step 4: Install Dependencies

After creating the Python application in cPanel:

1. **Access the application** in cPanel → "Web Applications" → Your App
2. **Click "Terminal"** or SSH into your server
3. **Navigate to your application directory**:
   ```bash
   cd /home/yourusername/react-builder/backend
   ```

4. **Activate the virtual environment** (cPanel creates this automatically):
   ```bash
   source /home/yourusername/virtualenv/react-builder/backend/3.11/bin/activate
   ```

5. **Install Python dependencies**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

### Step 5: Create Required Directories

```bash
cd /home/yourusername/react-builder/backend
mkdir -p builds
mkdir -p data
chmod 755 builds data
```

### Step 6: Verify Node.js/Yarn Access

The application needs to run `yarn install` and `yarn build`. Verify:

```bash
which node
which yarn
```

If not found, you may need to:
- Install Node.js via cPanel's Node.js selector
- Install Yarn: `npm install -g yarn`
- Add Node.js path to your PATH variable in cPanel

### Step 7: Test the Deployment

1. **Restart the application** in cPanel
2. **Test the API**:
   ```bash
   curl https://yourdomain.com/api/
   ```
   Expected response:
   ```json
   {"message": "React Static Site Builder API"}
   ```

3. **Test builds endpoint**:
   ```bash
   curl https://yourdomain.com/api/builds
   ```

---

## Important Modifications for cPanel

### 1. Update CORS Settings

In `server_standalone.py`, make sure CORS allows your domain:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com", "https://www.yourdomain.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 2. Fix File Paths

The app uses `Path(__file__).parent` which should work, but verify:
- Builds directory: `/home/yourusername/react-builder/backend/builds`
- Data file: `/home/yourusername/react-builder/backend/data/builds.json`

### 3. Port Configuration

**Important**: cPanel/Passenger handles ports automatically. You need to:

1. **Remove the `if __name__ == "__main__"` block** or modify it:
   ```python
   # Comment out or remove lines 643-660 in server_standalone.py
   # Passenger doesn't use this section
   ```

2. **Or create a separate file** for cPanel that doesn't include the uvicorn.run part

---

## Troubleshooting

### Issue: "Application failed to start"

**Solution**: Check logs in cPanel → Application → "Logs" section

Common causes:
- Missing dependencies: Reinstall via `pip install -r requirements.txt`
- Wrong Python version: Use Python 3.9+
- Path issues: Verify PYTHONPATH environment variable

### Issue: "Module not found" errors

**Solution**: Activate virtualenv and check installed packages:
```bash
source /home/yourusername/virtualenv/react-builder/backend/3.11/bin/activate
pip list | grep fastapi
```

### Issue: Builds fail with "yarn: command not found"

**Solution**: 
1. Install Yarn globally: `npm install -g yarn`
2. Add Node.js bin directory to PATH in cPanel environment variables:
   ```
   PATH=/home/yourusername/.nvm/versions/node/v18.x.x/bin:$PATH
   ```

### Issue: Permission denied errors

**Solution**: Fix permissions:
```bash
chmod -R 755 /home/yourusername/react-builder/backend
chmod 777 /home/yourusername/react-builder/backend/builds
chmod 777 /home/yourusername/react-builder/backend/data
```

### Issue: High memory usage / builds timeout

**Solution**: 
- React builds are resource-intensive
- Consider using a VPS instead of shared hosting
- Increase PHP memory limit in cPanel
- Optimize build process (remove dev dependencies)

---

## Limitations on Shared Hosting

⚠️ **This application may not work well on shared cPanel hosting because:**

1. **Resource Requirements**: Building React projects requires significant CPU/RAM
2. **Long-running processes**: Shared hosting often kills long-running processes
3. **Node.js/Yarn**: Not all shared hosts support these
4. **Disk space**: Multiple builds can consume lots of space
5. **Execution time limits**: Builds may exceed PHP/Python execution limits

### Recommended Hosting:
- ✅ **VPS with cPanel** (more resources, better control)
- ✅ **Cloud hosting** (AWS, DigitalOcean, Linode)
- ✅ **Docker container** (ideal for this app)
- ❌ **Shared hosting** (may face limitations)

---

## Alternative: API-Only Deployment

If you want to deploy just the API (without build functionality):

1. **Comment out build functions** in `server_standalone.py`:
   - `run_build_process()`
   - Build endpoints

2. **Remove build dependencies** from `requirements.txt`:
   - GitPython
   - subprocess-related packages

3. **Focus on**: Upload, storage, and download functionality only

---

## Production Checklist

Before going live:

- [ ] Install all dependencies via pip
- [ ] Create builds and data directories with proper permissions
- [ ] Configure CORS for your domain
- [ ] Test all API endpoints
- [ ] Verify Node.js/Yarn are accessible
- [ ] Set up automatic backups for `data/builds.json`
- [ ] Monitor disk space (builds directory)
- [ ] Set up error logging
- [ ] Test with actual React project builds
- [ ] Configure domain SSL certificate
- [ ] Set appropriate file upload limits

---

## Support Files Needed

You need these additional helper files in your backend directory:

### json_storage.py
Handles JSON file-based storage (already exists in your project)

### port_utils.py  
Port management utilities (already exists in your project)

### netlify_deployer.py
Netlify deployment integration (already exists in your project)

---

## Questions?

If you encounter issues:

1. **Check application logs** in cPanel
2. **Verify Python version** compatibility
3. **Test dependencies** in virtual environment
4. **Check file permissions** (755 for directories, 644 for files)
5. **Monitor resource usage** (CPU, RAM, disk)

---

## Summary

**What you need to do:**

1. ✅ Upload backend files to cPanel
2. ✅ Create `passenger_wsgi.py` file
3. ✅ Configure Python application in cPanel with correct paths
4. ✅ Install dependencies via pip in virtual environment
5. ✅ Create builds and data directories
6. ✅ Verify Node.js and Yarn are available
7. ✅ Test API endpoints
8. ✅ Update CORS settings for your domain

**Expected result:** API accessible at `https://yourdomain.com/api`
