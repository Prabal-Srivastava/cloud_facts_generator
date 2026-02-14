# Pre-Deployment Checklist ✅

Before deploying to Vercel, ensure everything is set up correctly.

## Required Files

Check that these files exist in your project:

- [ ] `vercel.json` (Vercel configuration)
- [ ] `requirements.txt` (Python dependencies)
- [ ] `api/index.py` (Backend API)
- [ ] `frontend/package.json` (Frontend dependencies)
- [ ] `frontend/src/App.tsx` (Main React component)
- [ ] `frontend/index.html` (HTML entry point)
- [ ] `.gitignore` (Git ignore file)

## File Verification

### Check vercel.json

Your `vercel.json` should contain:
```json
{
  "version": 2,
  "builds": [
    {
      "src": "api/index.py",
      "use": "@vercel/python"
    },
    ...
  ]
}
```

### Check requirements.txt

Should contain:
```
Flask==3.0.0
flask-cors==4.0.0
```

### Check api/index.py

Should have all the imports and routes:
- `from flask import Flask, jsonify, request`
- `from flask_cors import CORS`
- Routes: `/api/categories`, `/api/services`, etc.

### Check frontend/package.json

Should have the `vercel-build` script:
```json
"scripts": {
  "vercel-build": "npm run build"
}
```

### Check frontend/src/api.ts

Should have the production API URL:
```typescript
const API_BASE_URL = process.env.NODE_ENV === 'production' 
  ? '/api' 
  : 'http://localhost:5000/api';
```

## Local Testing

Before deploying, test locally:

### 1. Test Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python app.py
```

Visit: `http://localhost:5000/api/health`
Should return: `{"status": "healthy", ...}`

### 2. Test Frontend

```bash
cd frontend
npm install
npm run dev
```

Visit: `http://localhost:3000`
Should display the application.

### 3. Test Integration

With both servers running:
1. Open `http://localhost:3000`
2. Services should load automatically
3. Try filtering by category
4. Select 2+ services
5. Click "Compare Services"
6. Verify project ideas appear

## Git Setup

### Initialize Repository

```bash
git init
git add .
git commit -m "Initial commit"
```

### Create .gitignore

Ensure `.gitignore` excludes:
- `node_modules/`
- `venv/`
- `.vercel`
- `.env`

## Vercel Account

- [ ] Signed up at [vercel.com](https://vercel.com)
- [ ] Email verified
- [ ] Ready to connect GitHub (optional but recommended)

## Project Size Check

Run from project root:

```bash
# Windows PowerShell
$folderSize = (Get-ChildItem -Path . -Recurse -File | Where-Object {$_.FullName -notmatch '(node_modules|venv|\\.git)'} | Measure-Object -Property Length -Sum).Sum / 1MB
Write-Host "Project size (excluding node_modules/venv): $([math]::Round($folderSize, 2)) MB"
```

Should be under 100MB (typically around 1-2MB for this project).

## Common Issues to Fix Before Deploying

### Issue: Missing Dependencies

**Symptom**: Build fails with "Module not found"

**Fix**: 
- Add missing Python packages to `requirements.txt`
- Add missing npm packages to `frontend/package.json`

### Issue: TypeScript Errors

**Symptom**: Build fails with type errors

**Fix**: Run `npm run build` in frontend directory and fix errors

### Issue: API Routes Not Working

**Symptom**: 404 errors on `/api/*` endpoints

**Fix**: Verify `api/index.py` exists at project root

### Issue: CORS Errors

**Symptom**: Frontend can't connect to API

**Fix**: Already handled - `CORS(app)` in `api/index.py`

## Deployment Readiness Score

Answer these questions:

1. **Does the backend run locally?** Yes/No
2. **Does the frontend run locally?** Yes/No
3. **Can frontend connect to backend locally?** Yes/No
4. **Are all files committed to git?** Yes/No
5. **Is project size under 100MB?** Yes/No
6. **Do you have a Vercel account?** Yes/No

**All Yes?** → You're ready to deploy! 🚀

**Any No?** → Fix those items first.

## Next Steps

Once everything is checked:

1. **Option A - Git Deploy (Recommended)**
   - Push to GitHub
   - Import to Vercel
   - Deploy

2. **Option B - CLI Deploy**
   - `npm install -g vercel`
   - `vercel login`
   - `vercel --prod`

See [DEPLOY.md](./DEPLOY.md) for detailed instructions.

---

## Quick Commands Reference

```bash
# Test backend
cd backend
python app.py

# Test frontend
cd frontend
npm run dev

# Build frontend (test for errors)
cd frontend
npm run build

# Initialize git
git init
git add .
git commit -m "Ready for deployment"

# Deploy to Vercel
vercel --prod
```

---

**All set?** Head to [DEPLOY.md](./DEPLOY.md) for deployment steps!
