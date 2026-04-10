# Quick Start Guide - Get Started in 30 Seconds ⚡

## Windows Users 🪟

**Step 1: Double-click `run.bat`**
- Script will automatically setup everything
- Wait for completion

**Step 2: Open Browser**
```
http://127.0.0.1:5000
```

**Done!** 🎉

---

## Linux/Mac Users 🐧/🍎

**Step 1: Open Terminal**

```bash
chmod +x run.sh
./run.sh
```

**Step 2: Open Browser**
```
http://127.0.0.1:5000
```

**Done!** 🎉

---

## Manual Setup (Alternative)

### Windows & All Platforms

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run application
python app.py
```

Then open: `http://127.0.0.1:5000`

---

## 🖼️ Add Your Images

### Clothes Images
- Location: `images/clothes/` folder
- Format: JPG, PNG, GIF, WebP
- Size: ~500x600 pixels (recommended)
- Examples: shirt_1.jpg, pants_blue.png, dress.jpg

### Model Images
- Location: `images/models/` folder
- Format: JPG, PNG, GIF, WebP
- Size: ~500x600 pixels (recommended)
- Examples: model_1.jpg, model_2.jpg, model_3.jpg

### Directory Structure Example
```
images/
├── clothes/
│   ├── shirt_1.jpg
│   ├── shirt_2.png
│   ├── pants_blue.jpg
│   └── dress.jpg
│
└── models/
    ├── model_1.jpg
    ├── model_2.jpg
    └── model_3.jpg
```

---

## ⚡ Usage Instructions

### 1. Select Clothes
Click on any clothing item in the left panel

### 2. Select Model
Click on any model in the right panel

### 3. Generate Preview
Click **"🚀 Generate Preview"** button in the center

### 4. View Result
Your preview appears in the center instantly

---

## 🔧 Quick Troubleshooting

| Issue | Solution |
|-------|----------|
| Python not found | Install Python 3.8+ from python.org |
| Port 5000 in use | Edit `app.py`, change port to 5001 |
| Images not showing | Check `images/clothes/` and `images/models/` folders |
| Module errors | Run: `pip install -r requirements.txt` |
| Slow processing | Use smaller images (max 500x600) |

---

## 🌐 Test the Application

After starting, try these URLs:

```
http://127.0.0.1:5000/api/clothes     - List all clothes
http://127.0.0.1:5000/api/models      - List all models
http://127.0.0.1:5000/api/status      - Check status
```

---

## 📦 Generate Sample Images (Optional)

For testing without your own images:

```bash
python generate_samples.py
```

This creates 6 colored shirts and 3 model silhouettes automatically.

---

## 💡 Tips for Best Results

1. **Use quality images** - Clear, well-lit photos work best
2. **Standard size** - Keep images around 500x600 pixels
3. **Clean background** - Solid or simple backgrounds blend better
4. **Variety** - Add multiple clothes and models
5. **Clear subjects** - Clear clothing shapes work better

---

## 🚀 Next Steps

1. ✅ Run the application
2. ✅ Add your images
3. ✅ Try different combinations
4. ✅ Share results
5. ✅ Customize colors/styles (edit index.css)
6. ✅ Deploy online (if desired)

---

## 📚 Full Documentation

For complete information, see:
- `README.md` - Full project documentation
- `DOCUMENTATION.md` - Technical details
- `app.py` - Backend code comments
- `index.html` - Frontend code comments

---

## 🎉 Have Fun!

That's it! Enjoy your virtual try-on experience.

**Questions?** Check README.md or the source code comments.

---

**Cloth Changer - Virtual Try-On Application**
