"""Out-of-Distribution (OOD) Detector for future imaging models.

Before a deep-learning model (like DenseNet for chest X-rays) can
influence a patient's score, the image must pass this OOD gate.
If the image is too different from the training data, the AI output
is rejected (falls back to T6 or completely ignored).
"""

class OODDetector:
    """A placeholder gate for future medical imaging AI."""

    def __init__(self, threshold: float = 0.85):
        self.threshold = threshold

    def is_in_distribution(self, confidence_score: float) -> bool:
        """Check if an image model's confidence is high enough to trust.
        
        In a real system, this would use statistical distance (e.g., Mahalanobis distance)
        from the training distribution.
        """
        if confidence_score >= self.threshold:
            return True
        return False
