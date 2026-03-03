import numpy as np

def fuse_predictions(cnn_pred, nlp_pred, w_cnn=0.7, w_nlp=0.3):
    """
    Weighted Average Fusion of CNN and NLP predictions.
    
    Args:
    - cnn_pred (numpy array): Softmax output from CNN model (e.g., [0.1, 0.8, 0.1])
    - nlp_pred (numpy array): Softmax output from NLP model (e.g., [0.2, 0.7, 0.1])
    - w_cnn (float): Weight for CNN prediction
    - w_nlp (float): Weight for NLP prediction
    
    Returns:
    - final_class (int): Index of the predicted class with highest probability
    - final_confidence (float): Confidence score of the prediction
    - fused_probs (numpy array): The combined probability distribution
    """
    
    # Ensure inputs are numpy arrays
    cnn_pred = np.array(cnn_pred)
    nlp_pred = np.array(nlp_pred)
    
    # Calculate weighted sum
    fused_probs = (w_cnn * cnn_pred) + (w_nlp * nlp_pred)
    
    # Get the class with highest probability
    final_class = np.argmax(fused_probs)
    final_confidence = fused_probs[final_class]
    
    return final_class, final_confidence, fused_probs

# Example usage
if __name__ == "__main__":
    cnn_out = [0.1, 0.8, 0.1]
    nlp_out = [0.2, 0.7, 0.1]
    cls, conf, prob = fuse_predictions(cnn_out, nlp_out)
    print(f"Predicted Class: {cls}, Confidence: {conf:.2f}")
