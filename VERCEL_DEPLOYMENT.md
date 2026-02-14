# Deploying to Vercel

This guide will walk you through deploying the AWS Service Comparator application to Vercel.

## Prerequisites

1. **Vercel Account**: Sign up for free at [vercel.com](https://vercel.com)
2. **Vercel CLI** (optional but recommended): Install with `npm install -g vercel`
3. **Git Repository** (recommended): Push your code to GitHub, GitLab, or Bitbucket

## Project Structure for Vercel

The project has been configured for Vercel deployment with:

- `api/index.py` - Backend Flask API (runs as serverless functions)
- `frontend/` - React TypeScript frontend
- `vercel.json` - Vercel configuration
- `requirements.txt` - Python dependencies for the API

## Deployment Methods

### Method 1: Deploy via Vercel Dashboard (Recommended)

This is the easiest method and provides automatic deployments on git push.

#### Step 1: Push to Git Repository

1. Initialize git (if not already done):
```bash
git init
git add .
git commit -m "Initial commit"
```

2. Create a repository on GitHub/GitLab/Bitbucket and push your code:
```bash
git remote add origin <your-repo-url>
git branch -M main
git push -u origin main
```

#### Step 2: Import Project to Vercel

1. Go to [vercel.com/new](https://vercel.com/new)
2. Click "Import Project"
3. Select your Git provider and authorize Vercel
4. Choose your repository
5. Vercel will automatically detect the configuration from `vercel.json`
6. Click "Deploy"

That's it! Vercel will:
- Build your frontend
- Deploy your Flask API as serverless functions
- Provide you with a production URL

### Method 2: Deploy via Vercel CLI

If you prefer using the command line:

#### Step 1: Install Vercel CLI

```bash
npm install -g vercel
```

#### Step 2: Login to Vercel

```bash
vercel login
```

#### Step 3: Deploy from Project Root

Navigate to your project root directory:

```bash
cd D:\cloud_project_with_ai
```

For development/preview deployment:
```bash
vercel
```

For production deployment:
```bash
vercel --prod
```

The CLI will guide you through the process and ask:
- Set up and deploy? **Yes**
- Which scope? **Select your account**
- Link to existing project? **No** (for first deployment)
- What's your project's name? **aws-service-comparator** (or your choice)
- In which directory is your code located? **./** (press Enter)

Vercel will automatically use the `vercel.json` configuration.

## Configuration Details

### vercel.json Explained

```json
{
  "version": 2,
  "builds": [
    {
      "src": "api/index.py",
      "use": "@vercel/python"
    },
    {
      "src": "frontend/package.json",
      "use": "@vercel/static-build",
      "config": {
        "distDir": "frontend/dist"
      }
    }
  ]
}
```

This configuration:
- Builds the Python API as serverless functions
- Builds the React frontend as static files
- Routes `/api/*` requests to the Flask backend
- Serves everything else from the frontend

### API Routes

All API endpoints are available at `/api/*`:
- `/api/health`
- `/api/categories`
- `/api/services`
- `/api/services/:id`
- `/api/compare`
- `/api/project-ideas`

## Post-Deployment

After successful deployment, Vercel will provide you with:

1. **Production URL**: `https://your-project-name.vercel.app`
2. **Deployment Summary**: Details about the build and any issues

### Testing Your Deployment

1. Visit your production URL
2. Test the functionality:
   - Browse services
   - Filter by category
   - Select and compare services
   - Check project ideas generation

### Viewing Logs

To view logs in Vercel:
1. Go to your project dashboard
2. Click on "Deployments"
3. Select a deployment
4. Click "View Function Logs" to see API logs

## Automatic Deployments

Once connected to a Git repository, Vercel automatically:
- Deploys on every push to `main` branch (production)
- Creates preview deployments for pull requests
- Runs builds and tests

## Environment Variables (Optional)

If you need to add environment variables:

1. Go to your project settings in Vercel
2. Click "Environment Variables"
3. Add your variables
4. Redeploy for changes to take effect

## Custom Domain (Optional)

To add a custom domain:

1. Go to project settings
2. Click "Domains"
3. Add your domain
4. Follow the DNS configuration instructions

## Troubleshooting

### API Not Working

If API calls fail:
1. Check the Function Logs in Vercel dashboard
2. Verify `api/index.py` exists and is correct
3. Ensure `requirements.txt` is at the project root
4. Check CORS settings in the API

### Frontend Not Loading

If the frontend doesn't load:
1. Check build logs in Vercel dashboard
2. Verify `frontend/dist` was created during build
3. Check for TypeScript compilation errors
4. Ensure all dependencies are in `package.json`

### Build Failures

Common issues:
- **Missing dependencies**: Add them to `requirements.txt` or `package.json`
- **TypeScript errors**: Fix type errors in frontend code
- **Import errors**: Check all import paths are correct

## Performance Optimization

For better performance:

1. **Enable caching**: Vercel automatically caches static assets
2. **Edge network**: Your app is automatically distributed globally
3. **Serverless functions**: API automatically scales based on demand

## Costs

Vercel Free Tier includes:
- Unlimited deployments
- Automatic HTTPS
- 100GB bandwidth per month
- Serverless function executions

This is sufficient for most hobby and small projects.

## Support

- **Vercel Documentation**: [vercel.com/docs](https://vercel.com/docs)
- **Vercel Community**: [github.com/vercel/vercel/discussions](https://github.com/vercel/vercel/discussions)

---

## Quick Reference Commands

```bash
# Install Vercel CLI
npm install -g vercel

# Login
vercel login

# Deploy preview
vercel

# Deploy production
vercel --prod

# View deployment info
vercel inspect <url>

# Open project dashboard
vercel dashboard
```

## Success! 🎉

Your AWS Service Comparator is now live on Vercel with:
- ✅ Serverless Flask API
- ✅ Static React frontend
- ✅ Automatic HTTPS
- ✅ Global CDN
- ✅ Automatic scaling

Share your deployment URL with others to let them explore AWS services!
