# Cloth Changer - Virtual Try-On Application 👗

A modern web application for virtual clothing try-on. Select clothes and models to preview outfit combinations instantly.

**Virtual clothing preview application using Python, Flask, HTML, CSS, and JavaScript**

---

## 🎯 Features

✅ **3-Part Design** - Clothes selection, live preview, and model selection  
✅ **Modern UI** - Dark theme, gradients, smooth animations  
✅ **Image Processing** - Python-powered cloth overlay with blending  
✅ **Real-Time Preview** - Instant results  
✅ **File Upload** - Add new clothes and models  
✅ **Responsive Design** - Works on all devices  
✅ **RESTful API** - Easy backend integration  

---

## 📁 Project Structure

```
cloth-changer/
├── index.html              # Main HTML interface
├── index.css               # Styling and animations
├── app.py                  # Flask backend with image processing
├── requirements.txt        # Python dependencies
├── config.py              # Configuration settings
├── README.md              # This file
│
├── static/
│   └── script.js          # Frontend JavaScript
│
├── images/
│   ├── clothes/           # Put cloth images here
│   └── models/            # Put model images here
│
├── output/                # Processed output images
├── run.bat               # Windows setup script
└── run.sh                # Linux/Mac setup script
```

---

## ⚙️ Setup Instructions

### 1 Install Python
Ensure Python 3.8 or newer is installed.

**Download:** https://www.python.org/downloads/

### 2 Install Dependencies

```bash
# Navigate to project folder
cd cloth-changer

# Create virtual environment (recommended)
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Linux/Mac
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 3 Add Sample Images

Place your images in:
- **Clothes:** `images/clothes/` folder
- **Models:** `images/models/` folder

Supported formats: PNG, JPG, JPEG, GIF, WebP

### 4 Run the Application

```bash
python app.py
```

### 5 Open in Browser

```
http://127.0.0.1:5000
```

---

## 🖼️ How to Use

1. **Select Clothes** - Click on a cloth image (left side)
2. **Select Model** - Click on a model image (right side)
3. **Click Generate** - Press "🚀 Generate Preview" button
4. **View Result** - See the preview in the center

---

## 📸 Setting Up Sample Images

### For Clothes:
- Use flat lay or standalone clothing photos
- Recommended size: 500x600 pixels
- File names: `shirt1.jpg`, `pants_blue.png`, etc.

### For Models:
- Use full-body photos
- Recommended size: 500x600 pixels
- File names: `model1.jpg`, `model_female.png`, etc.

---

## 🔧 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/clothes` | Get all available clothes |
| GET | `/api/models` | Get all available models |
| POST | `/api/process` | Generate preview image |
| POST | `/api/upload` | Upload new image |
| GET | `/api/status` | Get application status |

---

## 🐍 Python Requirements

- **Flask** - Web framework
- **Flask-CORS** - Cross-origin support
- **Pillow** - Image handling
- **OpenCV** - Computer vision & image processing
- **NumPy** - Numerical operations

See `requirements.txt` for versions.

---

## 🎨 Customization

### Change Colors

Edit `index.css` CSS variables:

```css
:root {
    --primary-color: #6366f1;      /* Primary accent */
    --secondary-color: #ec4899;    /* Secondary accent */
    --dark-bg: #0f172a;            /* Background */
}
```

### Modify Image Processing

Edit `create_advanced_output()` in `app.py`:

```python
# Adjust blending ratio (0-1)
alpha = 0.65  # Higher = more clothes visible

# Modify cloth size
cloth_width_percentage = 0.7
cloth_height_percentage = 0.5
```

---

## 🚀 Generate Sample Images

Run this to create test images:

```bash
python generate_samples.py
```

This creates colored shirts and model silhouettes for testing.

---

## 🐛 Troubleshooting

### "Module not found" Error
```bash
pip install -r requirements.txt
```

### Port 5000 already in use
Edit `app.py`:
```python
app.run(port=5001)  # Use different port
```

### Images not appearing
1. Check images are in correct folder
2. Verify file names are correct
3. Clear browser cache (Ctrl+Shift+Delete)
4. Check file permissions

### Python version issue
```bash
# Check version
python --version

# Should be Python 3.8 or newer
```

---

## 📊 How Image Processing Works

### Step 1: Load Images
```python
model_img = cv2.imread(model_path)
cloth_img = cv2.imread(cloth_path)
```

### Step 2: Resize
Cloth is resized to fit on model (approximately 50% height, 70% width)

### Step 3: Position
Cloth is positioned around the chest/torso area

### Step 4: Blend
Images are blended using weighted addition:
- 65% cloth visibility
- 35% background visibility

### Step 5: Save
Output image is saved to `output/` folder

---

## 🌐 Deployment

### Simple HTTP Server
```bash
# Install Gunicorn
pip install gunicorn

# Run production server
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker (Optional)
```bash
# Build image
docker build -t cloth-changer .

# Run container
docker run -p 5000:5000 cloth-changer
```

---

## 📈 Performance Tips

✓ Use properly sized images (500x600)  
✓ Compress large images before upload  
✓ Use modern browsers for better performance  
✓ Clear output folder periodically  
✓ Consider caching for frequently used combinations  

---

## 🧪 Testing the API

```bash
# Get available clothes
curl http://127.0.0.1:5000/api/clothes

# Get available models
curl http://127.0.0.1:5000/api/models

# Check status
curl http://127.0.0.1:5000/api/status

# Process image
curl -X POST http://127.0.0.1:5000/api/process \
  -H "Content-Type: application/json" \
  -d '{"cloth": "shirt_1.jpg", "model": "model_1.jpg"}'
```

---

## 🔐 Security Notes

For production use:
- ✓ Add user authentication
- ✓ Implement input validation
- ✓ Use HTTPS
- ✓ Add rate limiting
- ✓ Sanitize file uploads
- ✓ Run behind proxy (Nginx/Apache)

---

## 📚 Learning Resources

- **Python:** https://docs.python.org/3/
- **Flask:** https://flask.palletsprojects.com/
- **OpenCV:** https://docs.opencv.org/
- **JavaScript:** https://developer.mozilla.org/

---

## 🎯 Future Enhancements

- [ ] Multiple clothing layers
- [ ] Real-time camera preview
- [ ] User accounts & history
- [ ] Advanced ML-based cloth detection
- [ ] 3D model support
- [ ] Mobile app (React Native)
- [ ] Cloud deployment
- [ ] AI segmentation for better accuracy

---

## 📄 License

Educational project - Free to use and modify.

---

## 👨‍💻 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create feature branch
3. Test thoroughly
4. Submit pull request

---

## 🙏 Acknowledgments

- Flask & OpenCV communities
- Python foundation
- All contributors

---

## 📞 Support

Having issues? Try:
1. Check README sections above
2. Open browser console (F12)
3. Check terminal output
4. Verify file structure
5. Search Google/Stack Overflow

---

**Made with ❤️ using Python, Flask, and JavaScript**

**Cloth Changer - Virtual Try-On Application**

**Version 1.0.0 - 2026**
