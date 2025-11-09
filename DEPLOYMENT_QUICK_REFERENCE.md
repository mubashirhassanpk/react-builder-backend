# 🚀 Quick Deployment Reference Card

## 📋 Deployment URLs (Fill these in after deployment)

```
Backend (Render):  https://_________________________.onrender.com
Frontend (Vercel): https://_________________________.vercel.app
```

---

## ⚡ Render Backend - Quick Deploy

### 1. Settings
```yaml
Name:           react-builder-backend
Runtime:        Python 3
Build Command:  pip install -r requirements.txt
Start Command:  uvicorn server_standalone:app --host 0.0.0.0 --port $PORT
```

### 2. Environment Variables
```
PYTHON_VERSION = 3.11.0
```

### 3. Test
```bash
curl https://YOUR-APP.onrender.com/api/
```

**✅ Expected:** `{"message": "React Static Site Builder API"}`

---

## ⚡ Vercel Frontend - Quick Deploy

### 1. Settings
```yaml
Framework:      Create React App (auto-detected)
Build Command:  yarn build (auto-detected)
Output Dir:     build (auto-detected)
```

### 2. Environment Variables
```
REACT_APP_BACKEND_URL = https://YOUR-BACKEND.onrender.com
```

⚠️ **IMPORTANT:** Replace with your actual Render URL!

### 3. Test
```
Open: https://YOUR-APP.vercel.app
```

**✅ Expected:** App loads, can upload files

---

## 🔗 Connection Checklist

- [ ] Backend deployed on Render ✅
- [ ] Backend URL copied: `https://________.onrender.com`
- [ ] Backend tested: `curl https://YOUR-APP.onrender.com/api/`
- [ ] Frontend `.env.production` updated with backend URL
- [ ] Frontend deployed on Vercel ✅
- [ ] Frontend environment variable set in Vercel dashboard
- [ ] Frontend redeployed after env var update
- [ ] Frontend tested: Open in browser
- [ ] No CORS errors in console
- [ ] File upload works
- [ ] Build process works

---

## 🐛 Quick Troubleshooting

### CORS Error
```python
# In server_standalone.py, verify:
allow_origins=["*"]  # or add your Vercel URL
```

### Backend not responding
```bash
# Check Render logs
# Verify Start Command uses: --host 0.0.0.0 --port $PORT
```

### Frontend can't connect to backend
```bash
# Verify in Vercel dashboard:
REACT_APP_BACKEND_URL = https://YOUR-BACKEND.onrender.com

# Then redeploy frontend!
```

### Environment variable not working
- Update in Vercel dashboard
- **Redeploy** (environment changes need redeployment!)
- Clear browser cache

---

## 📁 Files Created for You

### Backend Files
- ✅ `backend/render.yaml` - Render configuration
- ✅ `backend/server_standalone.py` - Updated with PORT support

### Frontend Files
- ✅ `frontend/vercel.json` - Vercel routing configuration
- ✅ `frontend/.env.production` - Production environment variables

### Documentation
- ✅ `RENDER_BACKEND_DEPLOYMENT.md` - Complete backend guide
- ✅ `VERCEL_FRONTEND_DEPLOYMENT.md` - Complete frontend guide
- ✅ `RENDER_VERCEL_COMPLETE_GUIDE.md` - End-to-end guide

---

## 💰 Cost Summary

**Free Tier (Both platforms):**
```
Render:  750 hours/month (cold starts after 15 min)
Vercel:  Unlimited deployments, 100GB bandwidth

Total: $0/month ✨
```

**Production (Recommended):**
```
Render Starter: $7/month (always on, no cold starts)
Vercel Hobby:   $0/month (free tier is sufficient)

Total: ~$7/month 🎯
```

---

## 🚀 Deploy Commands

### Push to GitHub
```bash
git add .
git commit -m "Deploy to production"
git push origin main
```

**Both Render and Vercel will auto-deploy!** 🎉

---

## 📊 Test APIs Directly

### Backend Health
```bash
curl https://YOUR-APP.onrender.com/api/
```

### List Builds
```bash
curl https://YOUR-APP.onrender.com/api/builds
```

### Upload Test (use Postman)
```bash
POST https://YOUR-APP.onrender.com/api/build/upload
```

---

## 🔄 Redeploy Instructions

### Redeploy Backend
```bash
# Option 1: Push to GitHub (automatic)
git push origin main

# Option 2: Manual trigger in Render dashboard
Dashboard → Your Service → Manual Deploy
```

### Redeploy Frontend
```bash
# Option 1: Push to GitHub (automatic)
git push origin main

# Option 2: Manual trigger in Vercel dashboard
Dashboard → Your Project → Deployments → Redeploy
```

---

## 🎯 Quick Access Links

**Dashboards:**
- Render: https://dashboard.render.com
- Vercel: https://vercel.com/dashboard

**Your Apps:**
- Backend: https://YOUR-APP.onrender.com
- Frontend: https://YOUR-APP.vercel.app

---

## ✅ Success Criteria

Your deployment is successful when:

1. ✅ Backend responds at: `https://YOUR-APP.onrender.com/api/`
2. ✅ Frontend loads at: `https://YOUR-APP.vercel.app`
3. ✅ No CORS errors in browser console
4. ✅ Can upload a ZIP file
5. ✅ Build completes successfully
6. ✅ Can download the built files
7. ✅ Preview works in browser

---

## 📞 Need Help?

**Read detailed guides:**
- Backend: `/app/RENDER_BACKEND_DEPLOYMENT.md`
- Frontend: `/app/VERCEL_FRONTEND_DEPLOYMENT.md`
- Complete: `/app/RENDER_VERCEL_COMPLETE_GUIDE.md`

**Check logs:**
- Render: Dashboard → Your Service → Logs
- Vercel: Dashboard → Your Project → Deployments → Logs

---

**Happy Deploying! 🚀**
