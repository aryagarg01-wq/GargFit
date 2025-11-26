# GargFit Deployment Guide

This guide will walk you through deploying GargFit to Render, making it accessible as a live website and installable PWA.

## Prerequisites

- A [GitHub](https://github.com) account
- A [Render](https://render.com) account (free tier available)
- Git installed on your computer

## Step 1: Prepare Your Repository

### 1.1 Initialize Git Repository (if not already done)

```bash
cd "/Users/aryag/Documents/tphs/software engineering/fitness tracker v1 copy"
git init
git add .
git commit -m "Initial commit - GargFit PWA ready for deployment"
```

### 1.2 Create GitHub Repository

1. Go to [GitHub](https://github.com/new)
2. Create a new repository (e.g., `gargfit-tracker`)
3. **Do NOT** initialize with README, .gitignore, or license (we already have these)
4. Copy the repository URL

### 1.3 Push to GitHub

```bash
git remote add origin YOUR_GITHUB_REPO_URL
git branch -M main
git push -u origin main
```

## Step 2: Deploy to Render

### 2.1 Create New Web Service

1. Log in to [Render Dashboard](https://dashboard.render.com/)
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub account if not already connected
4. Select your `gargfit-tracker` repository

### 2.2 Configure Web Service

Fill in the following settings:

| Setting | Value |
|---------|-------|
| **Name** | `gargfit` (or your preferred name) |
| **Region** | Choose closest to your location |
| **Branch** | `main` |
| **Runtime** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn app:app` |
| **Instance Type** | `Free` |

### 2.3 Add Environment Variables

In the **Environment Variables** section, add:

| Key | Value |
|-----|-------|
| `SECRET_KEY` | Generate a random string (see below) |
| `PYTHON_VERSION` | `3.11.6` |

**To generate a secure SECRET_KEY:**
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 2.4 Add PostgreSQL Database

1. In Render Dashboard, click **"New +"** → **"PostgreSQL"**
2. Configure:
   - **Name**: `gargfit-db`
   - **Database**: `gargfit`
   - **User**: (auto-generated)
   - **Region**: Same as your web service
   - **Instance Type**: `Free`
3. Click **"Create Database"**

### 2.5 Connect Database to Web Service

1. Go back to your web service settings
2. Scroll to **Environment Variables**
3. Click **"Add Environment Variable"**
4. Add:
   - **Key**: `DATABASE_URL`
   - **Value**: Click "Insert from service" → Select your PostgreSQL database → Select "Internal Database URL"

### 2.6 Deploy

1. Click **"Create Web Service"**
2. Render will automatically build and deploy your app
3. Wait for the build to complete (5-10 minutes)
4. Your app will be live at: `https://gargfit.onrender.com` (or your chosen name)

## Step 3: Initialize Database

After first deployment, you need to create the database tables:

1. Go to your web service in Render Dashboard
2. Click **"Shell"** tab
3. Run:
```bash
python
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

## Step 4: Test Your PWA

### On Desktop (Chrome/Edge)
1. Visit your deployed URL
2. Look for the install icon in the address bar
3. Click to install as desktop app

### On Mobile (iOS Safari)
1. Visit your deployed URL
2. Tap the Share button
3. Tap "Add to Home Screen"
4. The app will appear on your home screen

### On Mobile (Android Chrome)
1. Visit your deployed URL
2. Tap the menu (three dots)
3. Tap "Install app" or "Add to Home Screen"

## Step 5: Share Your App

Your app is now live! Share the URL with anyone:
- **Web URL**: `https://gargfit.onrender.com`
- Users can access it in their browser
- Users can install it as a PWA on their devices

## Troubleshooting

### Build Fails
- Check the build logs in Render Dashboard
- Ensure all dependencies are in `requirements.txt`
- Verify Python version matches `runtime.txt`

### App Crashes on Start
- Check the logs in Render Dashboard
- Verify `DATABASE_URL` is set correctly
- Ensure database tables are created (Step 3)

### Database Connection Issues
- Verify PostgreSQL database is running
- Check that `DATABASE_URL` environment variable is set
- Ensure database and web service are in the same region

### PWA Not Installing
- Ensure you're using HTTPS (Render provides this automatically)
- Check browser console for errors
- Verify `manifest.json` is accessible at `/manifest.json`

## Updating Your App

To deploy updates:

```bash
git add .
git commit -m "Description of changes"
git push origin main
```

Render will automatically detect the push and redeploy your app.

## Free Tier Limitations

Render's free tier includes:
- ✅ 750 hours/month (enough for one app running 24/7)
- ✅ Automatic HTTPS
- ✅ Custom domains supported
- ⚠️ Apps spin down after 15 minutes of inactivity
- ⚠️ First request after spin-down takes ~30 seconds

To keep your app always running, upgrade to a paid plan ($7/month).

## Custom Domain (Optional)

To use your own domain:
1. Go to your web service settings
2. Click **"Custom Domain"**
3. Add your domain
4. Update your domain's DNS settings as instructed
5. Render will automatically provision SSL certificate

## Support

- [Render Documentation](https://render.com/docs)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [PWA Documentation](https://web.dev/progressive-web-apps/)
