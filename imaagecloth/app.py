"""
Cloth Changer - Virtual Try-On Application
Python Flask Backend for Clothing Preview
"""

from flask import Flask, render_template, jsonify, request, send_file
from flask_cors import CORS
import os
import json
from PIL import Image
import numpy as np
from pathlib import Path
import cv2
from werkzeug.utils import secure_filename
from datetime import datetime
import logging

# Configure Flask App
app = Flask(__name__, static_folder='static', static_url_path='/static')
CORS(app)

# Configure upload settings
UPLOAD_FOLDER = 'images'
OUTPUT_FOLDER = 'output'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'avif'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Create necessary directories
os.makedirs(os.path.join(UPLOAD_FOLDER, 'clothes'), exist_ok=True)
os.makedirs(os.path.join(UPLOAD_FOLDER, 'models'), exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info("Starting Cloth Changer Application...")
logger.info(f"Clothes folder: {os.path.join(UPLOAD_FOLDER, 'clothes')}")
logger.info(f"Models folder: {os.path.join(UPLOAD_FOLDER, 'models')}")
logger.info(f"Output folder: {OUTPUT_FOLDER}")

# ============================================
# UTILITY FUNCTIONS
# ============================================

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_image_files(folder_type):
    """Get all images from clothes or models folder"""
    folder_path = os.path.join(UPLOAD_FOLDER, folder_type)
    images = []
    
    if not os.path.exists(folder_path):
        return images
    
    for filename in os.listdir(folder_path):
        if allowed_file(filename):
            images.append({
                'name': filename,
                'path': f'/images/{folder_type}/{filename}'
            })
    
    return images

def resize_image(image_path, width=500, height=600):
    """Resize image to standard size"""
    img = Image.open(image_path)
    img = img.resize((width, height), Image.Resampling.LANCZOS)
    return img

def overlay_cloth_on_model(model_path, cloth_path, output_path):
    """
    Combine cloth with model image using overlay techniques
    This is a simplified version - for production, you'd use more advanced CV techniques
    """
    try:
        # Convert AVIF to RGB/BGR if needed
        model_img = load_image_cv2(model_path)
        cloth_img = load_image_cv2(cloth_path)
        
        if model_img is None or cloth_img is None:
            return False
        
        # Resize images
        model_height, model_width = model_img.shape[:2]
        
        # Resize cloth to fit on model (approximately 65% of model width/height for shirt area)
        cloth_height = int(model_height * 0.5)
        cloth_width = int(model_width * 0.65)
        cloth_resized = cv2.resize(cloth_img, (cloth_width, cloth_height), interpolation=cv2.INTER_LINEAR)
        
        # Calculate position (center top area of model)
        y_offset = int(model_height * 0.15)  # Start from upper chest area
        x_offset = int((model_width - cloth_width) / 2)  # Center horizontally
        
        # Create output image
        output_img = model_img.copy()
        
        # Extract cloth image alpha/transparency and blend
        # For simple blending without alpha, we'll use weighted addition
        
        if cloth_resized.shape[0] + y_offset <= model_height and cloth_resized.shape[1] + x_offset <= model_width:
            # Region of interest where cloth will be placed
            roi = output_img[y_offset:y_offset + cloth_height, x_offset:x_offset + cloth_width]
            
            # Blend images (70% cloth, 30% background)
            blended = cv2.addWeighted(cloth_resized, 0.7, roi, 0.3, 0)
            
            # Place blended region back
            output_img[y_offset:y_offset + cloth_height, x_offset:x_offset + cloth_width] = blended
        
        # Save output
        cv2.imwrite(output_path, output_img)
        logger.info(f"Image processed successfully: {output_path}")
        return True
        
    except Exception as e:
        logger.error(f"Error in overlay_cloth_on_model: {str(e)}")
        return False

def load_image_cv2(image_path):
    """Load image with support for AVIF and other formats"""
    try:
        # For AVIF format, use PIL to load and convert to numpy array
        if image_path.lower().endswith('.avif'):
            img = Image.open(image_path)
            if img.mode == 'RGBA':
                img = img.convert('RGB')
            img_array = np.array(img)
            # Convert RGB to BGR for OpenCV
            return cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
        else:
            # For other formats, use OpenCV
            img = cv2.imread(image_path)
            return img
    except Exception as e:
        logger.error(f"Error loading image {image_path}: {str(e)}")
        return None

def create_advanced_output(model_path, cloth_path, output_path):
    """
    Advanced cloth fitting using image processing
    Attempts to better blend clothing with model
    """
    try:
        # Load images with AVIF support
        model = load_image_cv2(model_path)
        cloth = load_image_cv2(cloth_path)
        
        if model is None or cloth is None:
            return False
        
        model_h, model_w = model.shape[:2]
        
        # Resize cloth to model dimensions
        cloth_resized = cv2.resize(cloth, (int(model_w * 0.7), int(model_h * 0.6)))
        cloth_h, cloth_w = cloth_resized.shape[:2]
        
        # Position cloth in the torso area
        y_pos = int(model_h * 0.2)
        x_pos = int((model_w - cloth_w) / 2)
        
        # Create output
        output = model.copy()
        
        # Blend region
        if y_pos + cloth_h <= model_h:
            roi = output[y_pos:y_pos + cloth_h, x_pos:x_pos + cloth_w]
            
            # Apply Gaussian blur for smoother blend
            cloth_blurred = cv2.GaussianBlur(cloth_resized, (5, 5), 0)
            
            # Alpha blend
            alpha = 0.65
            blended = cv2.addWeighted(cloth_blurred, alpha, roi, 1 - alpha, 0)
            output[y_pos:y_pos + cloth_h, x_pos:x_pos + cloth_w] = blended
        
        cv2.imwrite(output_path, output)
        return True
        
    except Exception as e:
        logger.error(f"Error in create_advanced_output: {str(e)}")
        return False

# ============================================
# ROUTES
# ============================================

@app.route('/')
def index():
    """Serve main HTML file"""
    return send_file('index.html', mimetype='text/html')

@app.route('/api/clothes', methods=['GET'])
def get_clothes():
    """Get all available clothes"""
    clothes = get_image_files('clothes')
    return jsonify(clothes)

@app.route('/api/models', methods=['GET'])
def get_models():
    """Get all available models"""
    models = get_image_files('models')
    return jsonify(models)

@app.route('/api/process', methods=['POST'])
def process_image_endpoint():
    """Process image - combine cloth with model"""
    try:
        data = request.get_json()
        cloth_name = data.get('cloth')
        model_name = data.get('model')
        
        if not cloth_name or not model_name:
            return jsonify({'success': False, 'message': 'Cloth and model names required'}), 400
        
        # Construct file paths
        cloth_path = os.path.join(UPLOAD_FOLDER, 'clothes', secure_filename(cloth_name))
        model_path = os.path.join(UPLOAD_FOLDER, 'models', secure_filename(model_name))
        
        # Verify files exist
        if not os.path.exists(cloth_path) or not os.path.exists(model_path):
            return jsonify({'success': False, 'message': 'Cloth or model file not found'}), 404
        
        # Create output filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_filename = f"output_{timestamp}.jpg"
        output_path = os.path.join(OUTPUT_FOLDER, output_filename)
        
        # Process image
        success = create_advanced_output(model_path, cloth_path, output_path)
        
        if success:
            return jsonify({
                'success': True,
                'output_path': f'/output/{output_filename}',
                'message': 'Image processed successfully'
            })
        else:
            return jsonify({'success': False, 'message': 'Failed to process image'}), 500
            
    except Exception as e:
        logger.error(f"Error in process_image_endpoint: {str(e)}")
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Upload cloth or model image"""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'message': 'No file provided'}), 400
        
        file = request.files['file']
        file_type = request.form.get('type', 'cloth')  # 'cloth' or 'model'
        
        if file.filename == '':
            return jsonify({'success': False, 'message': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'success': False, 'message': 'File type not allowed'}), 400
        
        if file.content_length > MAX_FILE_SIZE:
            return jsonify({'success': False, 'message': 'File too large'}), 400
        
        # Save file
        filename = secure_filename(file.filename)
        folder = 'clothes' if file_type == 'cloth' else 'models'
        filepath = os.path.join(UPLOAD_FOLDER, folder, filename)
        file.save(filepath)
        
        logger.info(f"File uploaded: {filepath}")
        
        return jsonify({
            'success': True,
            'message': 'File uploaded successfully',
            'filename': filename
        })
        
    except Exception as e:
        logger.error(f"Error in upload_file: {str(e)}")
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/images/<category>/<filename>', methods=['GET'])
def serve_image(category, filename):
    """Serve images from clothes or models folder"""
    try:
        filepath = os.path.join(UPLOAD_FOLDER, category, secure_filename(filename))
        if os.path.exists(filepath):
            # Determine MIME type for AVIF
            if filepath.lower().endswith('.avif'):
                return send_file(filepath, mimetype='image/avif')
            else:
                return send_file(filepath)
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        logger.error(f"Error serving image: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/output/<filename>', methods=['GET'])
def serve_output(filename):
    """Serve output images"""
    try:
        filepath = os.path.join(OUTPUT_FOLDER, secure_filename(filename))
        if os.path.exists(filepath):
            return send_file(filepath)
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        logger.error(f"Error serving output: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/status', methods=['GET'])
def get_status():
    """Get application status"""
    clothes_count = len(get_image_files('clothes'))
    models_count = len(get_image_files('models'))
    
    return jsonify({
        'status': 'running',
        'clothes_available': clothes_count,
        'models_available': models_count,
        'version': '1.0.0'
    })

# ============================================
# ERROR HANDLERS
# ============================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

# ============================================
# MAIN
# ============================================

if __name__ == '__main__':
    logger.info("Starting Cloth Changer Application...")
    logger.info(f"Clothes folder: {os.path.join(UPLOAD_FOLDER, 'clothes')}")
    logger.info(f"Models folder: {os.path.join(UPLOAD_FOLDER, 'models')}")
    logger.info(f"Output folder: {OUTPUT_FOLDER}")
    
    # Run Flask app
    app.run(
        debug=True,
        host='127.0.0.1',
        port=5000,
        use_reloader=True
    )
