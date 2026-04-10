# 📋 Project Documentation

## Cloth Changer - Virtual Try-On Application (2026)

---

## 📌 Summary

A modern web application for virtual clothing try-on. Users can select different clothes and models, and a Python backend combines them to generate preview images.

---

## 🎯 Project Goals

✅ **Simple Interface** - Clean, easy-to-use UI  
✅ **Fast Processing** - Instant results  
✅ **Scalable** - Easy to add new images  
✅ **Modern Design** - Attractive and responsive  
✅ **Educational** - Learn Python, Flask, HTML, CSS  

---

## 📦 Project Files Structure

### Core Files:
```
index.html        - Main HTML interface
index.css         - Styling and animations
app.py            - Flask backend with image processing
config.py         - Configuration settings
requirements.txt  - Python dependencies
```

### Frontend:
```
static/script.js  - Frontend JavaScript functionality
```

### Setup Scripts:
```
run.bat          - Windows automated setup
run.sh           - Linux/Mac setup script
generate_samples.py - Create sample test images
```

### Documentation:
```
README.md        - Complete project guide
QUICKSTART.md    - Quick start guide
DOCUMENTATION.md - This file
```

### Directories:
```
images/
  ├── clothes/   - Place cloth images here
  └── models/    - Place model images here

static/          - Static files (JS, CSS)
output/          - Processed output images
```

---

## 🔧 Technical Details

### Frontend Stack:
- **HTML5** - Semantic markup
- **CSS3** - Animations, Gradients, Grid layout
- **JavaScript (Vanilla)** - Fetch API, DOM manipulation

### Backend Stack:
- **Python 3.8+** - Programming language
- **Flask 3.0** - Web framework
- **OpenCV** - Computer vision library
- **Pillow (PIL)** - Image manipulation
- **NumPy** - Numerical operations

### Architecture:
```
Client Browser
      ↓
   Fetch API (HTTP)
      ↓
Flask Server
  ├── /api/clothes       → List clothes
  ├── /api/models        → List models
  ├── /api/process       → Combine images
  ├── /api/upload        → Upload files
  ├── /images/{type}     → Serve images
  └── /output/{file}     → Serve results
      ↓
   Python Image Processing
  (OpenCV, Pillow, NumPy)
```

---

## 🖼️ How Image Processing Works

### Step 1: Image Loading
```python
model_img = cv2.imread(model_path)
cloth_img = cv2.imread(cloth_path)
```

### Step 2: Resizing
```python
# Resize cloth to match model dimensions
cloth_resized = cv2.resize(cloth_img, (width, height))
```

### Step 3: Positioning
```python
# Position cloth on torso area
y_pos = model_height * 0.2
x_pos = (model_width - cloth_width) / 2
```

### Step 4: Blending
```python
# Blend cloth with background
alpha = 0.65  # 65% cloth, 35% background
blended = cv2.addWeighted(cloth_resized, alpha, roi, 1-alpha, 0)
```

### Step 5: Save Output
```python
cv2.imwrite(output_path, output_img)
```

---

## API Endpoints

### GET /api/clothes
**Description:** Get list of all available clothes

**Response:**
```json
[
  {"name": "shirt_1.jpg", "path": "/images/clothes/shirt_1.jpg"},
  {"name": "pants_blue.jpg", "path": "/images/clothes/pants_blue.jpg"}
]
```

### GET /api/models
**Description:** Get list of all available models

**Response:**
```json
[
  {"name": "model_1.jpg", "path": "/images/models/model_1.jpg"},
  {"name": "model_2.jpg", "path": "/images/models/model_2.jpg"}
]
```

### POST /api/process
**Description:** Generate preview by overlaying cloth on model

**Request Body:**
```json
{
  "cloth": "shirt_1.jpg",
  "model": "model_1.jpg"
}
```

**Response:**
```json
{
  "success": true,
  "output_path": "/output/output_20260404_120530.jpg",
  "message": "Image processed successfully"
}
```

### POST /api/upload
**Description:** Upload new image file

**Form Data:**
```
file: (image file)
type: cloth|model
```

**Response:**
```json
{
  "success": true,
  "filename": "new_shirt.jpg",
  "message": "File uploaded successfully"
}
```

---

## 📊 Database Schema (For Future Use)

```sql
-- Users Table
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username VARCHAR(100),
    email VARCHAR(100),
    created_at DATETIME
);

-- Clothes Table
CREATE TABLE clothes (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100),
    filename VARCHAR(100),
    category VARCHAR(50),
    uploaded_by INTEGER,
    created_at DATETIME,
    FOREIGN KEY (uploaded_by) REFERENCES users(id)
);

-- Models Table
CREATE TABLE models (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100),
    filename VARCHAR(100),
    uploaded_by INTEGER,
    created_at DATETIME,
    FOREIGN KEY (uploaded_by) REFERENCES users(id)
);

-- Results Table
CREATE TABLE results (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    cloth_id INTEGER,
    model_id INTEGER,
    output_filename VARCHAR(100),
    created_at DATETIME,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (cloth_id) REFERENCES clothes(id),
    FOREIGN KEY (model_id) REFERENCES models(id)
);
```

---

## 🔐 Security Considerations

### Current Implementation:
- ✅ File type validation
- ✅ Secure filename handling
- ✅ File size limits
- ✅ CORS enabled for testing

### For Production Deployment:
- 🔒 Add HTTPS/SSL encryption
- 🔒 Implement user authentication
- 🔒 Add CSRF protection tokens
- 🔒 Implement rate limiting
- 🔒 Sanitize all user inputs
- 🔒 Prevent SQL injection
- 🔒 Run behind reverse proxy (Nginx/Apache)

---

## 🚀 Performance Optimization

### Image Processing:
```python
# ✓ Good - Smaller images
size = (500, 600)

# ✗ Avoid - Very large images
size = (4000, 6000)
```

### Caching Implementation:
```python
from functools import lru_cache

@lru_cache(maxsize=100)
def process_image(cloth, model):
    # Processing logic
    pass
```

### Image Compression:
```python
# Compress output for faster delivery
cv2.imwrite(output_path, output_img, 
            [cv2.IMWRITE_JPEG_QUALITY, 85])
```

### Best Practices:
- Use images sized around 500x600 pixels
- Compress images before upload
- Clear output folder periodically
- Consider implementing thumbnail generation
- Use CDN for static files on cloud

---

## 🧪 Testing Checklist

### Manual Testing:
- [ ] All clothes images display correctly
- [ ] All model images display correctly
- [ ] Clothes selection works properly
- [ ] Model selection works properly
- [ ] Generate button processes images
- [ ] Output preview displays correctly
- [ ] File upload functionality works
- [ ] API endpoints respond correctly
- [ ] Error messages display clearly
- [ ] Application responsive on mobile

### Automated Testing (Future):
```python
import pytest

def test_clothes_api():
    response = client.get('/api/clothes')
    assert response.status_code == 200
    assert isinstance(response.json, list)

def test_models_api():
    response = client.get('/api/models')
    assert response.status_code == 200
    assert isinstance(response.json, list)

def test_process_image():
    response = client.post('/api/process',
        json={'cloth': 'test.jpg', 'model': 'test.jpg'})
    assert response.status_code == 200
```

---

## 📈 Future Enhancements

### Short Term (v1.1):
- [ ] Database integration (SQLite/PostgreSQL)
- [ ] User registration and login
- [ ] Image gallery and history
- [ ] Download processed images
- [ ] Share output via social media

### Medium Term (v2.0):
- [ ] Multiple clothing layers
- [ ] Adjustable clothing size
- [ ] Color customization
- [ ] Real-time preview on webcam
- [ ] Undo/Redo functionality
- [ ] Favorites/bookmarks

### Long Term (v3.0+):
- [ ] AI-powered cloth detection
- [ ] 3D model support
- [ ] AR/VR integration
- [ ] Mobile app (React Native/Flutter)
- [ ] Cloud deployment
- [ ] Advanced ML segmentation

---

## 🐛 Known Issues & Troubleshooting

| Issue | Cause | Solution |
|-------|-------|----------|
| Cloth not visible | Image too small | Use larger images (500x600+) |
| Poor blending | Low quality images | Use high-resolution photos |
| Slow processing | Large file sizes | Reduce image dimensions |
| Port 5000 busy | Another service using port | Change port in app.py |
| Module not found | Dependencies not installed | Run pip install -r requirements.txt |
| Images not loading | Wrong folder path | Verify images in correct directories |

---

## 📚 Learning Resources

### Python Documentation:
- Official Python: https://www.python.org/
- Python Guide: https://docs.python-guide.org/
- Real Python: https://realpython.com/

### Flask Documentation:
- Flask Official: https://flask.palletsprojects.com/
- Flask-RESTx: https://flask-restx.readthedocs.io/
- Miguel Grinberg's Flask Tutorial: https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world

### Computer Vision:
- OpenCV Documentation: https://docs.opencv.org/
- OpenCV Python Tutorials: https://docs.opencv.org/master/d6/d00/tutorial_py_root.html
- OpenCV PyPI: https://pypi.org/project/opencv-python/

### Web Development:
- MDN Web Docs: https://developer.mozilla.org/
- HTML Spec: https://html.spec.whatwg.org/
- CSS Tricks: https://css-tricks.com/

---

## 📞 Common Troubleshooting

### "ModuleNotFoundError: No module named 'flask'"
```bash
# Install all dependencies
pip install -r requirements.txt

# Or install specific package
pip install Flask
```

### "Port 5000 already in use"
```python
# Edit app.py and change the port:
if __name__ == '__main__':
    app.run(port=5001)  # Use different port
```

### "Images not found"
- Check images are in correct folder: `images/clothes/` and `images/models/`
- Verify file names match exactly (case-sensitive on Linux/Mac)
- Ensure images are not corrupted
- Check file permissions are readable

### "Python version compatibility"
```bash
# Check Python version
python --version

# Should be Python 3.8 or newer
# If using Python 2, use 'python3' command instead
```

---

## 📄 Version History

### v1.0.0 (2026-04-04)
- ✨ Initial release
- ✨ Basic cloth overlay functionality
- ✨ Modern dark-themed UI
- ✨ Flask backend with OpenCV
- ✨ Responsive design
- ✨ RESTful API endpoints

### Planned Releases
- v1.1 - Database integration, user accounts
- v2.0 - Advanced features, ML integration
- v3.0 - 3D/AR/VR support

---

## 👨‍💻 Contributing

Want to contribute? Here's how:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test thoroughly
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

---

## 📄 License

This project is for educational purposes and is free to use and modify.

---

## 🙏 Acknowledgments

- Flask and Pallets team
- OpenCV community
- Python Foundation
- All open-source contributors

---

## 📞 Support & Help

Having issues? Try these steps:

1. **Read documentation** - Check README.md and QUICKSTART.md
2. **Check logs** - Look at terminal output for error messages
3. **Browser console** - Open F12 and check JavaScript errors
4. **Verify setup** - Ensure all files and folders are in place
5. **Search online** - Use error message to search Stack Overflow/Google
6. **Check GitHub Issues** - See if others faced similar problem

---

**Made with ❤️ using Python, Flask, HTML, CSS, and JavaScript**

**Cloth Changer - Virtual Try-On Application**

**Version 1.0.0 - 2026**

**Last Updated: April 4, 2026**

