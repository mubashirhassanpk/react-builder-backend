# 🌐 Complete Render + Vercel Deployment Guide

## 🎯 Deployment Strategy Overview

**Backend on Render + Frontend on Vercel = Perfect Combination!**

```
┌──────────────────────────────────────────────────────────┐
│                                                          │
│  🌍 Production Architecture                             │
│                                                          │
│  Frontend (Vercel)          Backend (Render)            │
│  ⚡ React App      ←────→   🚀 FastAPI                  │
│  vercel.app                  onrender.com               │
│                                                          │
│  ✓ Static hosting           ✓ Python runtime           │
│  ✓ Global CDN               ✓ Long-running processes   │
│  ✓ Auto HTTPS               ✓ Build processing         │
│  ✓ Free tier                ✓ Persistent storage       │
│                                                          │
└──────────────────────────────────────────────────────────┘
```

---

## 📋 Quick Start Checklist

### Prerequisites
- [ ] GitHub account
- [ ] Git installed locally
- [ ] Node.js and Yarn installed
- [ ] Your app code ready

### Deployment Order
1. **Deploy Backend First** (Render)
2. **Get Backend URL**
3. **Deploy Frontend** (Vercel) with backend URL
4. **Test Integration**

---

## 🚀 Part 1: Deploy Backend on Render

### Step 1: Prepare Backend Files

**Files needed:**
```
backend/
├── server_standalone.py     ✅ Main app
├── json_storage.py          ✅ Storage handler
├── port_utils.py            ✅ Utilities
├── netlify_deployer.py      ✅ Deployment handler
├── requirements.txt         ✅ Dependencies
├── render.yaml              ✅ Config (created for you)
└── data/                    ✅ Will be created
    └── builds.json
```

### Step 2: Update Backend for Production

**Edit `server_standalone.py` - Update CORS:**

Find the CORS middleware section and update:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",              # Local development
        "https://your-app.vercel.app",        # Production frontend
        "https://*.vercel.app",                # All Vercel preview URLs
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Update start command for Render:**

The app should listen on `$PORT` environment variable:

```python
# server_standalone.py - main entry point
if __name__ == "__main__":
    import uvicorn
    import os
    
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="info")
```

### Step 3: Push to GitHub

```bash
cd /app
git init
git add .
git commit -m "Initial commit for Render + Vercel deployment"
git remote add origin https://github.com/yourusername/react-builder.git
git push -u origin main
```

### Step 4: Deploy on Render

1. **Go to [render.com](https://render.com)** and sign up with GitHub

2. **Create New Web Service:**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository

3. **Configure:**
   ```
   Name: react-builder-backend
   Region: Oregon (or closest to users)
   Branch: main
   Root Directory: backend (if mono-repo) or leave empty
   Runtime: Python 3
   Build Command: pip install -r requirements.txt
   Start Command: uvicorn server_standalone:app --host 0.0.0.0 --port $PORT
   ```

4. **Environment Variables:**
   - `PYTHON_VERSION` = `3.11.0`

5. **Select Plan:**
   - Free (for testing)
   - Starter $7/mo (recommended for production)

6. **Create Web Service**

7. **Wait for deployment** (5-10 minutes)

8. **Get your URL:** `https://react-builder-backend.onrender.com`

### Step 5: Test Backend

```bash
curl https://your-backend.onrender.com/api/
# Expected: {"message": "React Static Site Builder API"}

curl https://your-backend.onrender.com/api/builds
# Expected: []
```

**✅ Backend is live!** Note down your Render URL.

---

## ⚡ Part 2: Deploy Frontend on Vercel

### Step 1: Update Frontend Configuration

**Update `.env.production` with your Render backend URL:**

```bash
# /app/frontend/.env.production
REACT_APP_BACKEND_URL=https://your-backend.onrender.com
REACT_APP_VERSION=1.0.0
```

**⚠️ Replace `your-backend.onrender.com` with your actual Render URL!**

### Step 2: Test Locally (Optional)

```bash
cd /app/frontend
yarn install
yarn build
# Test that build succeeds
```

### Step 3: Push Frontend to GitHub

If using separate repos:

```bash
cd /app/frontend
git init
git add .
git commit -m "Initial frontend commit"
git remote add origin https://github.com/yourusername/react-builder-frontend.git
git push -u origin main
```

Or use same repo with both frontend and backend.

### Step 4: Deploy on Vercel

1. **Go to [vercel.com](https://vercel.com)** and sign up with GitHub

2. **Import Project:**
   - Click "Add New..." → "Project"
   - Select your repository
   - Vercel auto-detects Create React App

3. **Configure (if needed):**
   ```
   Framework Preset: Create React App (auto-detected)
   Root Directory: ./ (or frontend/ if mono-repo)
   Build Command: yarn build (auto-detected)
   Output Directory: build (auto-detected)
   Install Command: yarn install (auto-detected)
   ```

4. **Environment Variables:**
   - Name: `REACT_APP_BACKEND_URL`
   - Value: `https://your-backend.onrender.com`
   - Environment: Production, Preview, Development

5. **Deploy**

6. **Wait for build** (2-5 minutes)

7. **Get your URL:** `https://your-app.vercel.app`

### Step 5: Update Backend CORS

**Now that you have your Vercel URL, update backend CORS:**

```python
# In server_standalone.py
allow_origins=[
    "http://localhost:3000",
    "https://your-app.vercel.app",  # Your actual Vercel URL
    "https://*.vercel.app",
]
```

Commit and push - Render will auto-deploy.

### Step 6: Test Frontend

1. Open `https://your-app.vercel.app`
2. Open browser console (F12)
3. Test uploading a file
4. Check Network tab for API calls
5. Verify no CORS errors

**✅ Frontend is live and connected!**

---

## 🔗 Part 3: Integration Testing

### Test Complete Flow

#### Test 1: Upload ZIP
1. Create a simple React app ZIP
2. Upload via frontend
3. Wait for build
4. Download result
5. Preview in browser

#### Test 2: Paste Code
1. Paste React component:
   ```jsx
   import React from 'react';
   
   function App() {
     return <h1>Hello from Vercel!</h1>;
   }
   
   export default App;
   ```
2. Build and download

#### Test 3: GitHub Clone
1. Enter repository URL: `https://github.com/facebook/create-react-app`
2. Wait for clone and build
3. Download result

#### Test 4: Netlify Deploy (Optional)
1. Complete a build
2. Enter Netlify token
3. Deploy
4. Verify deployed site

---

## 🔧 Configuration Files Created

### 1. `/app/backend/render.yaml`
Render deployment configuration

### 2. `/app/frontend/vercel.json`
Vercel routing and headers configuration

### 3. `/app/frontend/.env.production`
Production environment variables

**All files are ready to use!**

---

## 🌍 Environment Variables Summary

### Backend (Render)
```
PYTHON_VERSION=3.11.0
PORT=(auto-generated by Render)
```

### Frontend (Vercel)
```
REACT_APP_BACKEND_URL=https://your-backend.onrender.com
REACT_APP_VERSION=1.0.0
```

---

## 🚨 Troubleshooting

### Issue: CORS Errors

**Symptoms:** Frontend can't connect to backend, console shows CORS error

**Solution:**
1. Verify backend CORS includes your Vercel URL
2. Redeploy backend after CORS update
3. Clear browser cache
4. Check backend logs on Render

### Issue: Environment Variable Not Working

**Symptoms:** Frontend still trying to connect to localhost

**Solution:**
1. Verify `REACT_APP_BACKEND_URL` is set in Vercel
2. **Redeploy frontend** (env changes need redeployment)
3. Check `.env.production` is committed to repo
4. Clear browser cache

### Issue: Backend Build Fails

**Symptoms:** Render build fails during deployment

**Solution:**
1. Check `requirements.txt` has all dependencies
2. Verify Python version compatibility
3. Check Render build logs
4. Test build locally: `pip install -r requirements.txt`

### Issue: Frontend Build Fails

**Symptoms:** Vercel build fails

**Solution:**
1. Check `package.json` dependencies
2. Test build locally: `yarn build`
3. Check Vercel build logs
4. Verify Node.js version compatibility

### Issue: Builds Disappear on Render Free Tier

**Symptoms:** Uploaded builds are lost after restart

**Solution:**
1. **Render free tier has ephemeral storage**
2. Upgrade to paid plan with persistent disk
3. Or use external storage (S3, Cloudinary)
4. Or accept temporary nature for demo purposes

---

## 💰 Cost Summary

### Free Tier (Perfect for Testing)

**Render Backend:**
- ✅ 750 hours/month free
- ⚠️ Spins down after 15 min inactivity
- ⚠️ Cold starts (10-30 sec)
- ⚠️ Ephemeral storage

**Vercel Frontend:**
- ✅ Unlimited deployments
- ✅ 100GB bandwidth/month
- ✅ Always fast (CDN)
- ✅ Persistent (static files)

**Total: $0/month** ✨

### Production (Recommended)

**Render Starter:**
- $7/month
- Always on (no cold starts)
- Add persistent disk (+$1/GB/month)

**Vercel Hobby:**
- Free (sufficient for most apps)
- Or Pro $20/month (for teams)

**Total: ~$8-10/month**

---

## 📊 Performance Expectations

### Response Times

**Frontend (Vercel):**
- First load: ~500ms (global CDN)
- Subsequent loads: ~100ms (cached)
- Very fast worldwide ⚡

**Backend (Render):**
- Free tier: 10-30s cold start
- Paid tier: <100ms (always on)
- API calls: ~200-500ms

### Build Times

**Small React project:**
- Upload → Build → Download: 2-5 minutes

**Large React project:**
- Upload → Build → Download: 5-15 minutes

---

## 🔒 Security Checklist

- [ ] HTTPS enabled on both (automatic)
- [ ] CORS properly configured
- [ ] Environment variables not in code
- [ ] Secrets in Render/Vercel dashboards only
- [ ] Security headers configured (vercel.json)
- [ ] No sensitive data in logs
- [ ] Rate limiting considered for production

---

## 🎯 Production Deployment Checklist

### Backend (Render)
- [ ] Deployed and running
- [ ] Health check passes (`/api/`)
- [ ] CORS includes Vercel domain
- [ ] Environment variables set
- [ ] Logs monitored
- [ ] Consider paid plan for production
- [ ] Persistent storage configured if needed

### Frontend (Vercel)
- [ ] Deployed and running
- [ ] `REACT_APP_BACKEND_URL` points to Render
- [ ] All pages load correctly
- [ ] No console errors
- [ ] Build succeeds
- [ ] Custom domain added (optional)

### Integration
- [ ] Frontend can call backend APIs
- [ ] No CORS errors
- [ ] File uploads work
- [ ] Builds complete successfully
- [ ] Downloads work
- [ ] All features tested end-to-end

---

## 🚀 Going Live

### 1. Final Testing
```bash
# Test backend
curl https://your-backend.onrender.com/api/

# Test frontend
open https://your-app.vercel.app
```

### 2. Monitor First Users
- Watch Render logs
- Watch Vercel analytics
- Monitor errors
- Check performance

### 3. Post-Launch
- Set up error tracking (Sentry)
- Enable analytics
- Monitor costs
- Collect user feedback

---

## 📚 Additional Resources

### Documentation
- [Render Docs](https://render.com/docs)
- [Vercel Docs](https://vercel.com/docs)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)
- [React Deployment](https://create-react-app.dev/docs/deployment/)

### Your Dashboards
- [Render Dashboard](https://dashboard.render.com)
- [Vercel Dashboard](https://vercel.com/dashboard)

---

## 🎉 Summary

✅ **Backend on Render**
- FastAPI server
- Python 3.11
- JSON file storage
- Build processing
- Free tier or $7/mo

✅ **Frontend on Vercel**
- React app
- Global CDN
- Automatic deployments
- Free tier (generous)

✅ **Perfect Combination**
- Easy deployment
- Low cost
- Good performance
- Production ready

---

## 🆘 Need Help?

**Backend issues:**
- Check `/app/RENDER_BACKEND_DEPLOYMENT.md`
- View Render logs

**Frontend issues:**
- Check `/app/VERCEL_FRONTEND_DEPLOYMENT.md`
- View Vercel logs

**Integration issues:**
- Verify environment variables
- Check CORS configuration
- Test API endpoints directly

---

**You're ready to deploy! 🚀**

**Your URLs:**
- 🚀 Backend: `https://your-backend.onrender.com`
- ⚡ Frontend: `https://your-app.vercel.app`