// Cloth Changer - Virtual Try-On Application
// Frontend JavaScript Logic

let selectedCloth = null;
let selectedModel = null;

// Initialize when page loads
document.addEventListener('DOMContentLoaded', () => {
    loadClothes();
    loadModels();
    setupEventListeners();
});

// Load clothes from server
async function loadClothes() {
    try {
        const response = await fetch('/api/clothes');
        const clothes = await response.json();

        const gallery = document.getElementById('clothesGallery');
        gallery.innerHTML = '';

        if (clothes.length === 0) {
            gallery.innerHTML = '<p style="grid-column: 1/-1; color: #94a3b8;">No clothes available. Please upload some first.</p>';
            return;
        }

        clothes.forEach(cloth => {
            const item = createGalleryItem(cloth, 'cloth');
            gallery.appendChild(item);
        });
    } catch (error) {
        console.error('Error loading clothes:', error);
        document.getElementById('clothesGallery').innerHTML = '<p style="color: #ef4444;">Error loading clothes</p>';
    }
}

// Load models from server
async function loadModels() {
    try {
        const response = await fetch('/api/models');
        const models = await response.json();

        const gallery = document.getElementById('modelsGallery');
        gallery.innerHTML = '';

        if (models.length === 0) {
            gallery.innerHTML = '<p style="grid-column: 1/-1; color: #94a3b8;">No models available. Please upload some first.</p>';
            return;
        }

        models.forEach(model => {
            const item = createGalleryItem(model, 'model');
            gallery.appendChild(item);
        });
    } catch (error) {
        console.error('Error loading models:', error);
        document.getElementById('modelsGallery').innerHTML = '<p style="color: #ef4444;">Error loading models</p>';
    }
}

// Create gallery item
function createGalleryItem(item, type) {
    const div = document.createElement('div');
    div.className = 'gallery-item';
    div.innerHTML = `<img src="${item.path}" alt="${item.name}" loading="lazy">`;

    div.addEventListener('click', () => selectItem(item, type, div));

    div.dataset.name = item.name;
    div.dataset.path = item.path;

    return div;
}

// Select cloth or model item
function selectItem(item, type, element) {
    const prevSelected = document.querySelectorAll(`.${type === 'cloth' ? 'clothes' : 'models'}-gallery .selected`);
    prevSelected.forEach(el => el.classList.remove('selected'));

    element.classList.add('selected');

    if (type === 'cloth') {
        selectedCloth = item;
        updateSelectedInfo('cloth', item.name);
        displaySelectedImages(); // Show selected image immediately
    } else {
        selectedModel = item;
        updateSelectedInfo('model', item.name);
        displaySelectedImages(); // Show selected image immediately
    }
}

// Display selected cloth and model images in preview
function displaySelectedImages() {
    const preview = document.getElementById('previewContainer');

    if (!selectedCloth && !selectedModel) {
        preview.innerHTML = '<div class="placeholder"><p>📸 Your preview will appear here</p><p>Select clothes and model, then click Generate</p></div>';
        return;
    }

    let html = '<div class="preview-items">';

    if (selectedCloth) {
        html += `
            <div class="preview-item">
                <p class="preview-label">Selected Cloth</p>
                <img src="${selectedCloth.path}" alt="Selected Cloth" loading="lazy" class="preview-img">
                <p class="img-name">${selectedCloth.name}</p>
            </div>
        `;
    }

    if (selectedModel) {
        html += `
            <div class="preview-item">
                <p class="preview-label">Selected Model</p>
                <img src="${selectedModel.path}" alt="Selected Model" loading="lazy" class="preview-img">
                <p class="img-name">${selectedModel.name}</p>
            </div>
        `;
    }

    html += '</div>';
    preview.innerHTML = html;
}

// Update selected info display
function updateSelectedInfo(type, name) {
    const infoElement = document.getElementById(type === 'cloth' ? 'selectedClothInfo' : 'selectedModelInfo');
    infoElement.innerHTML = `<p>✓ Selected: ${name}</p>`;
    infoElement.classList.add('active');
}

// Setup event listeners
function setupEventListeners() {
    const processBtn = document.getElementById('processBtn');
    processBtn.addEventListener('click', processImage);
}

// Process image - combine cloth with model
async function processImage() {
    if (!selectedCloth || !selectedModel) {
        alert('Please select both cloth and model to generate preview!');
        return;
    }

    const processBtn = document.getElementById('processBtn');
    const loading = document.getElementById('loading');

    processBtn.disabled = true;
    loading.style.display = 'block';

    try {
        const response = await fetch('/api/process', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                cloth: selectedCloth.name,
                model: selectedModel.name
            })
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const result = await response.json();

        if (result.success) {
            displayOutput(result.output_path);
        } else {
            alert('Error: ' + result.message);
        }
    } catch (error) {
        console.error('Error processing image:', error);
        alert('Error: ' + error.message);
    } finally {
        processBtn.disabled = false;
        loading.style.display = 'none';
    }
}

// Display output image
function displayOutput(imagePath) {
    const preview = document.getElementById('previewContainer');
    const timestamp = new Date().getTime();
    preview.innerHTML = `
        <div class="output-container">
            <div class="output-result">
                <p class="preview-label">Virtual Try-On Result</p>
                <img src="${imagePath}?t=${timestamp}" alt="Combined Output" loading="lazy" class="preview-img">
            </div>
        </div>
    `;
}

// Add image upload functionality
async function uploadImages(file, type) {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('type', type);

    try {
        const response = await fetch('/api/upload', {
            method: 'POST',
            body: formData
        });

        const result = await response.json();

        if (result.success) {
            if (type === 'cloth') {
                loadClothes();
            } else {
                loadModels();
            }
        } else {
            alert('Upload failed: ' + result.message);
        }
    } catch (error) {
        console.error('Upload error:', error);
        alert('Upload error: ' + error.message);
    }
}