# 🚀 Render Backend Deployment Guide

## Overview
Deploy your FastAPI backend (`server_standalone.py`) on Render - a modern cloud platform perfect for Python applications.

---

## Why Render?

✅ **Perfect for this app:**
- Free tier available (750 hours/month)
- Supports long-running processes
- Built-in CI/CD from GitHub
- Automatic HTTPS
- Better resources than shared hosting
- No cold starts on paid plans

✅ **What works:**
- React project building (Node.js + Yarn available)
- GitHub cloning
- File uploads
- Background tasks
- Netlify deployments

---

## Step-by-Step Deployment

### Step 1: Prepare Your Repository

#### Option A: Using Git (Recommended)

1. **Create a GitHub repository** (if not already done)
2. **Push your backend code:**
   ```bash
   cd /app/backend
   git init
   git add .
   git commit -m "Initial backend commit"
   git remote add origin https://github.com/yourusername/react-builder-backend.git
   git push -u origin main
   ```

#### Option B: Manual Upload
- You can also connect Render to your GitHub repo directly

### Step 2: Sign Up for Render

1. Go to [render.com](https://render.com)
2. Sign up with GitHub (easiest for deployment)
3. Verify your email

### Step 3: Create New Web Service

1. **Click "New +"** → **"Web Service"**

2. **Connect your repository:**
   - If using GitHub: Select your repository
   - If manual: Use "Public Git repository" and paste URL

3. **Configure the service:**

   | Field | Value |
   |-------|-------|
   | **Name** | `react-builder-backend` (or your choice) |
   | **Region** | Choose closest to your users |
   | **Branch** | `main` (or your default branch) |
   | **Root Directory** | Leave empty (or `backend` if mono-repo) |
   | **Runtime** | `Python 3` |
   | **Build Command** | `pip install -r requirements.txt` |
   | **Start Command** | `uvicorn server_standalone:app --host 0.0.0.0 --port $PORT` |

4. **Select Plan:**
   - **Free**: Good for testing (spins down after inactivity)
   - **Starter ($7/mo)**: Recommended for production (always on)

### Step 4: Configure Environment Variables

In Render dashboard, go to **Environment** tab and add:

| Key | Value | Notes |
|-----|-------|-------|
| `PYTHON_VERSION` | `3.11.0` | Python version |
| `PORT` | (auto-generated) | Render provides this |

**Optional variables** (add if needed):
- `NODE_VERSION` → `18.0.0` (for building React projects)
- Any API keys your app needs

### Step 5: Deploy

1. **Click "Create Web Service"**
2. **Wait for build** (5-10 minutes first time)
3. **Check logs** for any errors
4. **Your app will be live** at: `https://your-app-name.onrender.com`

### Step 6: Test Your Backend

Once deployed, test the API:

```bash
# Test health endpoint
curl https://your-app-name.onrender.com/api/

# Expected response:
{"message": "React Static Site Builder API"}

# Test builds endpoint
curl https://your-app-name.onrender.com/api/builds

# Expected response:
[]
```

---

## Important Configuration Changes

### 1. Update CORS for Vercel

Edit `/app/backend/server_standalone.py` to allow your Vercel frontend:

```python
# Find this section (around line 50-60)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # Local development
        "https://your-app.vercel.app",  # Add your Vercel domain
        "https://*.vercel.app",  # Allow all Vercel preview deployments
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Or allow all origins** (less secure but easier):
```python
allow_origins=["*"]
```

### 2. Install Node.js/Yarn on Render

Render includes Node.js by default, but ensure Yarn is available.

Add to your `requirements.txt` or create a `render-build.sh`:

**Option A: Build script** (create `render-build.sh`):
```bash
#!/bin/bash
# Install Python dependencies
pip install -r requirements.txt

# Install Yarn (if not available)
if ! command -v yarn &> /dev/null
then
    npm install -g yarn
fi
```

Then update Build Command in Render:
```bash
bash render-build.sh
```

### 3. Persistent Storage (Important!)

⚠️ **Render's free tier has ephemeral storage** - files are lost on restart!

**Solutions:**

#### Option A: Render Disks (Recommended for paid plans)
1. Go to your service → **Disks** tab
2. Add a disk: `/app/backend/builds` (size: 1GB+)
3. This makes builds persist across restarts

#### Option B: External Storage (Free tier)
- Upload builds to S3/Cloudinary after creation
- Store only metadata in `builds.json`
- Download from external storage when needed

#### Option C: Accept Ephemeral Nature
- Builds are temporary
- Users download immediately
- Fine for testing/demo purposes

---

## Automatic Deployments

Render automatically deploys when you push to GitHub:

```bash
git add .
git commit -m "Update backend"
git push origin main
# Render will automatically rebuild and deploy!
```

---

## Monitoring & Logs

### View Logs
1. Render Dashboard → Your Service → **Logs** tab
2. Real-time log streaming
3. Filter by level (info, error, etc.)

### Monitor Usage
- Dashboard shows CPU, memory, bandwidth
- Free tier: 750 hours/month
- Paid tier: Always-on, better resources

---

## Troubleshooting

### ❌ Build Failed: "Module not found"
**Solution:** Check `requirements.txt` has all dependencies
```bash
pip freeze > requirements.txt
```

### ❌ Start Failed: "Port already in use"
**Solution:** Use `$PORT` environment variable (Render provides it)
```python
port = int(os.environ.get("PORT", 8000))
```

### ❌ "yarn: command not found" during builds
**Solution:** Add build script to install Yarn:
```bash
npm install -g yarn
```

### ❌ CORS errors from frontend
**Solution:** Update CORS origins in `server_standalone.py`:
```python
allow_origins=["https://your-app.vercel.app"]
```

### ❌ Files disappear after restart (Free tier)
**Solution:** 
- Upgrade to paid plan with Render Disk
- Or use external storage (S3)
- Or accept ephemeral nature for demos

### ❌ Build timeout
**Solution:** 
- Optimize `requirements.txt` (remove unused packages)
- Use `requirements_cpanel.txt` (minimal version)
- Upgrade to paid plan (more resources)

---

## Cost Breakdown

### Free Tier
- ✅ 750 hours/month
- ✅ Automatic HTTPS
- ⚠️ Spins down after 15 min inactivity
- ⚠️ Cold starts (10-30 seconds)
- ⚠️ Ephemeral storage

### Starter Plan ($7/month)
- ✅ Always on (no cold starts)
- ✅ More CPU/RAM
- ✅ Can add persistent disks
- ✅ Better for production

---

## Production Checklist

- [ ] Backend deployed on Render
- [ ] CORS configured for Vercel domain
- [ ] Environment variables set
- [ ] Health check endpoint tested
- [ ] Build endpoints tested
- [ ] Logs monitoring set up
- [ ] Consider paid plan for production
- [ ] Set up persistent storage if needed
- [ ] Configure custom domain (optional)
- [ ] Set up monitoring/alerts

---

## Next Steps

1. ✅ Backend deployed on Render
2. 🔄 Deploy frontend on Vercel (see `VERCEL_FRONTEND_DEPLOYMENT.md`)
3. 🔗 Update frontend environment variable with Render URL
4. 🧪 Test end-to-end functionality

---

## Useful Commands

```bash
# View logs (from CLI)
render logs -s your-service-name

# Manual deploy trigger
render deploy -s your-service-name

# Check service status
render services list
```

---

## Resources

- [Render Documentation](https://render.com/docs)
- [Python on Render](https://render.com/docs/deploy-fastapi)
- [Render Free Tier](https://render.com/docs/free)
- [Your Backend URL](https://dashboard.render.com)

---

## Summary

✅ **Render is perfect for this backend**  
✅ **Easy GitHub integration**  
✅ **Automatic HTTPS & deployments**  
✅ **Free tier available for testing**  
⚠️ **Consider paid plan for production** (always-on + persistent storage)

**Your backend URL:** `https://your-app-name.onrender.com`

Use this URL in your Vercel frontend deployment! 🚀