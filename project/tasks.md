# Additional Tasks & Todo List

## 1. Data Collection (Critical)
- [ ] **Rice Blast**: Download 20-50 images of Rice Blast disease and place them in `dataset/Rice_Blast`.
- [ ] **Rice Brown Spot**: Download 20-50 images of Rice Brown Spot and save to `dataset/Rice_Brown_Spot`.
- [ ] **Wheat Rust**: Download 20-50 images of Wheat Rust and save to `dataset/Wheat_Rust`.
- [ ] **Wheat Loose Smut**: Download 20-50 images of Wheat Loose Smut and save to `dataset/Wheat_Loose_Smut`.
*Tip: You can find datasets on Kaggle.com by searching "Rice Leaf Disease" or "Wheat Disease".*

## 2. Model Training
- [ ] **Run Training Script**: After collecting data, run `python train_model.py` in the terminal.
- [ ] **Verify Model**: Ensure `cnn_model.h5` is updated (check the "Date Modified" timestamp).

## 3. System Testing
- [ ] **Test Normal Flow**: Upload a real image from your dataset and check if the prediction matches.
- [ ] **Test Encryption**: Check the `encrypted/` folder to ensure uploaded images are being saved with `.enc` extension.
- [ ] **Test Database**: Open `database.db` (using a tool like *DB Browser for SQLite*) to verify upload records are being inserted.

## 4. Final Polish & Documentation
- [ ] **Update "About" Section**: Customize the footer or add an "About" page with your name/details.
- [ ] **Prepare Project Report**: Take screenshots of the:
    - distinct disease results (4 types).
    - encrypted file folder.
    - terminal showing training accuracy.
