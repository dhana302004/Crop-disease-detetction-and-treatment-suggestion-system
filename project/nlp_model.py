import numpy as np
MODEL_NAME = "distilbert-base-multilingual-cased"
NUM_LABELS = 4
TRANSFORMERS_AVAILABLE = False # Force fast demo mode to prevent download hangs

class SymptomAnalyzer:
    def __init__(self):
        if not TRANSFORMERS_AVAILABLE:
            self.model = None
            return

        try:
            self.tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
            self.model = TFAutoModelForSequenceClassification.from_pretrained(MODEL_NAME, num_labels=NUM_LABELS, from_pt=True) 
        except Exception as e:
            try:
                self.model = TFAutoModelForSequenceClassification.from_pretrained(MODEL_NAME, num_labels=NUM_LABELS)
            except Exception as e2:
                print(f"Warning: NLP model initialization failed. {e2}")
                self.model = None

    def predict(self, text):
        # Fallback 1: If model is not loaded, use keyword matching (Robust Demo Mode)
        if not TRANSFORMERS_AVAILABLE or self.model is None:
            text = text.lower()
            # [Rice Blast, Rice Brown Spot, Wheat Rust, Wheat Loose Smut]
            if 'blast' in text: 
                return np.array([0.8, 0.1, 0.05, 0.05])
            if 'brown' in text or 'spot' in text: 
                return np.array([0.1, 0.8, 0.05, 0.05])
            if 'rust' in text or 'orange' in text: 
                return np.array([0.05, 0.05, 0.8, 0.1])
            if 'smut' in text or 'black' in text or 'powder' in text: 
                return np.array([0.05, 0.05, 0.1, 0.8])
            
            return np.array([0.25, 0.25, 0.25, 0.25])

        # Actual AI Prediction
        try:
            inputs = self.tokenizer(text, return_tensors="tf", padding=True, truncation=True, max_length=128)
            outputs = self.model(inputs)
            logits = outputs.logits
            probs = tf.nn.softmax(logits, axis=-1)
            return probs.numpy()[0]
        except Exception as e:
            print(f"Error during NLP prediction: {e}")
            return np.array([0.25, 0.25, 0.25, 0.25])

if __name__ == "__main__":
    analyzer = SymptomAnalyzer()
    print(analyzer.predict("Yellowing leaves"))
