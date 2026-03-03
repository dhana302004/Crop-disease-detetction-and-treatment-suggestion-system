import os
from flask import Flask, request, render_template, redirect, url_for, flash, send_from_directory
from werkzeug.utils import secure_filename
import sqlite3
import numpy as np
from PIL import Image
# Models and Security modules
try:
    from tensorflow.keras.models import load_model
    from tensorflow.keras.preprocessing import image
    CNN_MODEL_AVAILABLE = True
except ImportError:
    CNN_MODEL_AVAILABLE = False
    print("TensorFlow not found. CNN model disabled.")

from aes_encryption import encrypt_file, encrypt_text
from nlp_model import SymptomAnalyzer
from multimodal_fusion import fuse_predictions

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_session'  # Change for production

# Configuration
# Use absolute paths to avoid confusion
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
ENCRYPTED_FOLDER = os.path.join(BASE_DIR, 'encrypted')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['ENCRYPTED_FOLDER'] = ENCRYPTED_FOLDER

# Ensure directories exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(ENCRYPTED_FOLDER, exist_ok=True)

# Database Initialization
DATABASE = os.path.join(BASE_DIR, 'database.db')

def init_db():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    # Create tables
    c.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS uploads (id INTEGER PRIMARY KEY, filename TEXT, encrypted_path TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS predictions (id INTEGER PRIMARY KEY, disease TEXT, confidence REAL, treatment TEXT)''')
    conn.commit()
    conn.close()

init_db()

# Load Models
try:
    model_path = os.path.join(BASE_DIR, 'cnn_model.h5')
    if os.path.exists(model_path):
        cnn_model = load_model(model_path)
        print("CNN Model loaded.")
    else:
        print("Warning: 'cnn_model.h5' not found. Using dummy predictions.")
        cnn_model = None
except Exception as e:
    print(f"Error loading CNN model: {e}")
    cnn_model = None

try:
    nlp_analyzer = SymptomAnalyzer()
    print("NLP Model loaded.")
except Exception as e:
    print(f"Error loading NLP model: {e}")
    nlp_analyzer = None

# Diseases mapping (Example)
# Diseases mapping
DISEASES = ['Rice Blast', 'Rice Brown Spot', 'Wheat Rust', 'Wheat Loose Smut']
TREATMENTS = {
    'Rice Blast': {
        'cause': 'Fungal infection by Magnaporthe oryzae',
        'pesticide': 'Tricyclazole 75 WP @ 0.6g/L',
        'organic': 'Neem oil spray (3%)',
        'home_remedy': 'Baking soda spray (mix 1 tbsp baking soda with 1 liter water and a few drops of dish soap).',
        'prevention': 'Avoid excessive nitrogen fertilizer and maintain water level.'
    },
    'Rice Brown Spot': {
        'cause': 'Fungal infection by Cochliobolus miyabeanus',
        'pesticide': 'Mancozeb 75 WP @ 2.5g/L',
        'organic': 'Pseudomonas fluorescence',
        'home_remedy': 'Garlic-chili spray (Boil crushed garlic and chili in water, cool and spray to reduce fungal spread).',
        'prevention': 'Balanced nutrition management, use resistant varieties.'
    },
    'Wheat Rust': {
        'cause': 'Fungal infection by Puccinia species',
        'pesticide': 'Propiconazole 25 EC @ 1ml/L',
        'organic': 'Cow urine spray (diluted 1:10)',
        'home_remedy': 'Milk spray (Mix 1 part milk with 3 parts water and spray on leaves) can slow rust progression.',
        'prevention': 'Use resistant varieties and remove infected plants/barberry bushes.'
    },
    'Wheat Loose Smut': {
        'cause': 'Fungal infection by Ustilago tritici',
        'pesticide': 'Carboxin 75 WP @ 2g/kg seed',
        'organic': 'Hot water treatment of seeds (52-54°C for 10 min)',
        'home_remedy': 'Salt water soak (Soak seeds in 10% brine solution before planting to kill fungal spores).',
        'prevention': 'Use certified disease-free seeds.'
    }
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def preprocess_image(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0  # Normalize
    return img_array

def get_dummy_prediction():
    # Generate random probabilities for demo purposes
    probs = np.random.random(len(DISEASES))
    probs /= probs.sum()
    return probs

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'GET':
        return redirect(url_for('index'))

    if 'file' not in request.files:
        flash('No file part')
        return redirect(request.url)
    
    file = request.files['file']
    symptoms = request.form.get('symptoms', '')

    if file.filename == '':
        flash('No selected file')
        return redirect(request.url)

    if file and allowed_file(file.filename):
        try:
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            print(f"File saved to {filepath}")

            # Encrypt and store securely
            try:
                encrypted_data = encrypt_file(filepath)
                encrypted_filename = filename + ".enc"
                encrypted_path = os.path.join(app.config['ENCRYPTED_FOLDER'], encrypted_filename)
                with open(encrypted_path, "wb") as f:
                    f.write(encrypted_data)
                
                # Save to DB
                conn = sqlite3.connect(DATABASE)
                c = conn.cursor()
                c.execute("INSERT INTO uploads (filename, encrypted_path) VALUES (?, ?)", (filename, encrypted_path))
                conn.commit()
                conn.close()
            except Exception as e:
                print(f"Encryption failed: {e}")

            # CNN Prediction
            cnn_preds = get_dummy_prediction() # Default fallback
            if cnn_model:
                try:
                    processed_img = preprocess_image(filepath)
                    cnn_preds = cnn_model.predict(processed_img)[0]
                    print(f"CNN Preds: {cnn_preds}")
                except Exception as e:
                    print(f"CNN prediction failed: {e}")
            
            # NLP Prediction
            nlp_preds = get_dummy_prediction()
            if nlp_analyzer:
                try:
                    nlp_preds = nlp_analyzer.predict(symptoms)
                    print(f"NLP Preds: {nlp_preds}")
                except Exception as e:
                     print(f"NLP prediction failed: {e}")

            # Fusion
            final_class_idx, confidence, fused_probs = fuse_predictions(cnn_preds, nlp_preds)
            predicted_disease = DISEASES[final_class_idx] if final_class_idx < len(DISEASES) else "Unknown"
            print(f"Final Disease: {predicted_disease} with confidence {confidence}")
            confidence_percent = round(confidence * 100, 2)
            
            treatment_info = TREATMENTS.get(predicted_disease, {
                'cause': 'Unknown',
                'pesticide': 'Consult an expert.',
                'organic': 'General bio-pesticide.',
                'home_remedy': 'Keep the plant isolated and ensure good aeration.',
                'prevention': 'Use resistant varieties and maintain field hygiene.'
            })

            # Extra fusion details for "visible analysis"
            fusion_info = {
                'cnn_score': round(float(cnn_preds[final_class_idx]) * 100, 1),
                'nlp_score': round(float(nlp_preds[final_class_idx]) * 100, 1)
            }

            return render_template('result.html', 
                                   disease=predicted_disease, 
                                   confidence=confidence_percent,
                                   treatment=treatment_info,
                                   original_image=filename,
                                   fusion=fusion_info)

        except Exception as e:
            print(f"Error during analysis: {e}")
            flash(f"Error during analysis: {str(e)}")
            return redirect(url_for('index'))

    return redirect(url_for('index'))

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    print("\n" + "="*50)
    print("AI CROP DOCTOR SERVER STARTING...")
    print("URL: http://127.0.0.1:5001")
    print("="*50 + "\n")
    app.run(debug=True, port=5001)
