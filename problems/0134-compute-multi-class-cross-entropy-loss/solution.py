import numpy as np

def compute_cross_entropy_loss(predicted_probs: np.ndarray, true_labels: np.ndarray, epsilon = 1e-15) -> float:
    # Your code here
    clipped_probs = np.clip(predicted_probs, epsilon, 1.0 - epsilon)
    # axis = -1 cộng dồn theo từng mẫu (dồn hàng)
    sample_loss = -np.sum(true_labels * np.log(clipped_probs), axis=-1)
    return float(np.mean(sample_loss))