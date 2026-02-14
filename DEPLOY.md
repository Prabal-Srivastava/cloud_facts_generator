# Quick Deploy Guide 🚀

Deploy your AWS Service Comparator to Vercel in 5 minutes!

## Option 1: One-Click Deploy via Git (Easiest)

### Step 1: Push to GitHub

```powershell
# Initialize git repository
git init

# Add all files
git add .

# Commit
git commit -m "Ready for Vercel deployment"

# Create a new repository on GitHub, then:
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy on Vercel

1. Go to **[vercel.com](https://vercel.com)** and sign up/login
2. Click **"New Project"**
3. Click **"Import Git Repository"**
4. Select your repository
5. Click **"Deploy"**

✅ **Done!** Your app will be live at `https://your-project.vercel.app`

---

## Option 2: Deploy via CLI

### Step 1: Install Vercel CLI

```powershell
npm install -g vercel
```

### Step 2: Login

```powershell
vercel login
```

This will open a browser window for authentication.

### Step 3: Deploy

```powershell
# Make sure you're in the project root
cd D:\cloud_project_with_ai

# Deploy to production
vercel --prod
```

Follow the prompts:
- **Set up and deploy?** → Yes
- **Which scope?** → Select your account
- **Link to existing project?** → No
- **What's your project's name?** → aws-service-comparator (or any name)
- **In which directory is your code located?** → ./ (just press Enter)

✅ **Done!** Vercel will build and deploy your app.

---

## What Happens During Deployment?

Vercel will:

1. ✅ Install Python dependencies from `requirements.txt`
2. ✅ Install Node.js dependencies from `frontend/package.json`
3. ✅ Build the React frontend with Vite
4. ✅ Deploy Flask API as serverless functions
5. ✅ Configure routes automatically
6. ✅ Enable HTTPS
7. ✅ Distribute to global CDN

---

## After Deployment

### Your URLs

- **Frontend**: `https://your-project.vercel.app`
- **API**: `https://your-project.vercel.app/api/health`

### Test Your Deployment

```bash
# Health check
curl https://your-project.vercel.app/api/health

# Get services
curl https://your-project.vercel.app/api/services
```

---

## Updating Your Deployment

### If using Git (Automatic)

Just push to your main branch:

```bash
git add .
git commit -m "Update application"
git push
```

Vercel automatically rebuilds and deploys! 🎉

### If using CLI

```bash
vercel --prod
```

---

## Troubleshooting

### Build Failed?

Check the build logs in Vercel dashboard:
1. Go to your project
2. Click "Deployments"
3. Click on the failed deployment
4. View logs

Common issues:
- Missing dependencies → Add to `requirements.txt` or `package.json`
- TypeScript errors → Fix type errors in frontend
- API errors → Check `api/index.py`

### API Not Working?

1. Visit: `https://your-project.vercel.app/api/health`
2. Check Function Logs in Vercel dashboard
3. Ensure CORS is configured (already done in `api/index.py`)

---

## Environment Variables

If you need to add environment variables:

1. Go to Vercel dashboard → Your Project
2. Settings → Environment Variables
3. Add variables
4. Redeploy

---

## Custom Domain

Want to use your own domain?

1. Go to Project Settings → Domains
2. Add your domain
3. Update DNS records as instructed
4. Done!

---

## Free Tier Limits

Vercel Free includes:
- ✅ Unlimited deployments
- ✅ Automatic HTTPS
- ✅ 100GB bandwidth/month
- ✅ Serverless function executions

Perfect for this project!

---

## Need Help?

- 📖 [Full Deployment Guide](./VERCEL_DEPLOYMENT.md)
- 📚 [Vercel Docs](https://vercel.com/docs)
- 💬 [Vercel Community](https://github.com/vercel/vercel/discussions)

---

## Success Checklist ✅

After deployment, verify:

- [ ] Frontend loads at your Vercel URL
- [ ] Can browse AWS services
- [ ] Category filter works
- [ ] Can select services
- [ ] Comparison modal opens
- [ ] Project ideas appear with 2+ services
- [ ] API health endpoint responds: `/api/health`

---

**That's it! Your AWS Service Comparator is now live! 🎉**

Share your URL and let others explore AWS services!
