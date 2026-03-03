# AI-Enabled Multimodal Crop Disease Detection System

This is a complete final year project for detecting crop diseases using Image Processing (CNN) and Symptom Analysis (NLP).

## Features
- **Multimodal Detection**: Combines image analysis (CNN) and symptom text (NLP, Multilingual) for accurate diagnosis.
- **AES Encryption**: Securely encrypts and stores all uploaded data using AES-256.
- **Treatment Recommendations**: Provides pesticide, organic solutions, and prevention tips.
- **Modern UI**: Dark mode, glassmorphism design.

## Setup Instructions

1.  **Install Dependencies**
    Open a terminal in the project directory and run:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Train the AI Model**
    You need to feed the system images to learn from.
    1.  Create 4 folders inside a `dataset` folder: `Rice_Blast`, `Rice_Brown_Spot`, `Wheat_Rust`, `Wheat_Loose_Smut`.
    2.  Download 15-20 images for each disease (Google Images/Kaggle) and place them in the corresponding folders.
    3.  Run the training script:
    ```bash
    python train_model.py
    ```
    *(This will create the real `cnn_model.h5` file)*

3.  **Run the Application**
    ```bash
    python app.py
    ```

4.  **Access the System**
    Open your browser/browser and go to: [http://localhost:5000](http://localhost:5000)

## Project Structure
- `app.py`: Main Flask server.
- `cnn_model.h5`: The Convolutional Neural Network model (generated).
- `nlp_model.py`: Handles symptom analysis using DistilBERT.
- `aes_encryption.py`: Logic for encrypting user data.
- `multimodal_fusion.py`: Combines predictions from both models.
- `database.db`: SQLite database storing user uploads and history.

## Security
Uploaded images are encrypted immediately upon upload and stored with a `.enc` extension in the `encrypted` folder. The decryption key is managed by `aes_encryption.py`.
