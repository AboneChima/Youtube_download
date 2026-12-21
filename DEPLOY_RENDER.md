# Deploy to Render.com

Railway is having issues. Let's use Render.com instead (also free):

## Steps:

1. **Go to Render.com**: https://render.com/
2. **Sign up/Login** with GitHub
3. Click **"New +"** → **"Web Service"**
4. Connect your GitHub repository: `AboneChima/Youtube_download`
5. Configure:
   - **Name**: oracle-download
   - **Region**: Oregon (US West)
   - **Branch**: main
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 2 --timeout 120`
6. Add environment variable:
   - **Key**: `PYTHON_VERSION`
   - **Value**: `3.10.0`
7. Click **"Advanced"** → Add:
   - System packages: `ffmpeg`
8. Click **"Create Web Service"**

Render will build and deploy in 3-5 minutes. You'll get a URL like:
`https://oracle-download.onrender.com`

## Why Render instead of Railway?

- ✅ Easier FFmpeg installation
- ✅ Better free tier
- ✅ More stable deployments
- ✅ Clear error messages
- ✅ Built specifically for Python apps

Your app will work on Render!
