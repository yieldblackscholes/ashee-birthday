# 🎂 Ashee Gupta — 24th Birthday Surprise Website
### Built with Python + Streamlit · Deployable to Streamlit Cloud

---

## 📁 Folder Structure

```
ashee_birthday/
│
├── app.py                  ← Main Streamlit app (all sections)
├── requirements.txt        ← pip dependencies
├── create_placeholders.py  ← Helper: creates placeholder images
│
├── .streamlit/
│   └── config.toml         ← Theme & server config
│
└── assets/
    └── images/
        ├── photo_1.jpg     ← YOUR PHOTO HERE
        ├── photo_2.jpg     ← YOUR PHOTO HERE
        ├── photo_3.jpg     ...
        ├── ...
        └── photo_10.jpg    ← YOUR PHOTO HERE
```

---

## 🚀 Run Locally (VS Code)

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
streamlit run app.py
```

Opens automatically at → **http://localhost:8501**

---

## 📸 Adding Your Photos

1. Place your photos inside `assets/images/`
2. Name them exactly:
   ```
   photo_1.jpg
   photo_2.jpg
   photo_3.jpg
   ...
   photo_10.jpg
   ```
3. Accepted formats: `.jpg` `.jpeg` `.png` `.webp`
4. Refresh the browser — photos appear automatically ✅

> You can also run `python create_placeholders.py` to generate
> SVG placeholder files so the gallery always looks complete.

---

## 🌐 Deploy to Streamlit Cloud (Free)

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Birthday website for Ashee 🎂"
   git remote add origin https://github.com/YOUR_USERNAME/ashee-birthday.git
   git push -u origin main
   ```

2. **Go to** → https://share.streamlit.io

3. Click **"New app"**

4. Fill in:
   - **Repository:** `YOUR_USERNAME/ashee-birthday`
   - **Branch:** `main`
   - **Main file:** `app.py`

5. Click **Deploy** 🚀

Your live URL will be:
```
https://ashee-birthday-XXXXXXXX.streamlit.app
```

---

## ✏️ Customising Content

| What to change         | Where in `app.py`                    |
|------------------------|---------------------------------------|
| Birthday message       | `SECTION 2 — BIRTHDAY MESSAGE`        |
| Timeline memories      | `TIMELINE` list in Section 4          |
| Wishes cards           | `WISHES` list in Section 5            |
| Final reveal message   | `FINAL_MSG` variable in Section 6     |
| Colours / fonts        | `GLOBAL_CSS` block at the top         |
| Birthday date text     | Footer at the very bottom             |

---

## 🎨 Features

| Feature              | Status |
|----------------------|--------|
| Animated particle background | ✅ |
| Scroll progress bar  | ✅     |
| Floating glassmorphism nav | ✅ |
| Hero with typewriter effect | ✅ |
| Confetti on button click | ✅  |
| Birthday message card | ✅    |
| 10-photo gallery (masonry) | ✅ |
| Memories timeline    | ✅     |
| 4 wishes cards       | ✅     |
| Final message reveal | ✅     |
| Responsive mobile layout | ✅ |
| Streamlit Cloud ready | ✅    |

---

Made with 💜 for Ashee's 24th Birthday · 11 June 2025
