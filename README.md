# Makhesh — Portfolio

A single-page portfolio: Works (with case-study popups and project videos), About, Toolbox stickers, Certifications and Contact. Plain HTML, CSS and JavaScript. No build step.

## Run locally (VS Code)
1. Open this folder in VS Code.
2. Install the **Live Server** extension, right-click `index.html`, choose **Open with Live Server**.
   (You can also just double-click `index.html`.)

## Edit your content
Everything is at the top of `js/main.js`:
- `LINKS` : email, phone, GitHub, resume (add a LinkedIn/Instagram key and it appears automatically)
- `PLACEHOLDER_PHOTO_1/2` : About photos (`assets/photos/`)
- `PROJECTS`, `THUMBS`, `VIDEOS` : project cards, thumbnails (`assets/thumbs/`) and videos (`assets/videos/`)
- `NEXUS_LOGO_URL`, `NEXUS_SHOTS`, `NEXUS_LINKS` : NexusAI logo, real screenshots, GitHub/demo URLs
- `NX_SEC` : NexusAI case-study sections (status: `ok`, `tbc`, `dr`)
- `CERTS`, `TOOLS` : certifications and toolbox stickers

Replace a video by dropping a new `.mp4` with the same file name into `assets/videos/`, or set a YouTube embed URL in `VIDEOS`.

## Push to GitHub
```bash
git init
git add .
git commit -m "Add portfolio"
git branch -M main
git remote add origin https://github.com/makhesh46/portfolio.git
git push -u origin main
```
Create the empty `portfolio` repo on GitHub first.

## Deploy (free)
- **GitHub Pages:** repo → Settings → Pages → Branch `main` / root.
- **Vercel / Netlify:** import the repo; framework "Other", no build command, output directory `.`

## NexusAI video
`tools/nexusai_video.py` renders the 60-second 1080p video (needs `pip install pillow numpy` and `ffmpeg`):
```bash
python tools/nexusai_video.py 0 1440 assets/videos/nexusai.mp4
```
To use a real dashboard screenshot in scene 7, save it as `nexus_dashboard.png` next to the script's `SHOT` path and re-render.
