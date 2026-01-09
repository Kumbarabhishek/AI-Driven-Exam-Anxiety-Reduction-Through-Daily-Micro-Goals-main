import numpy as np
import pandas as pd

class ScoringEngine:
    """
    Anxiety-Centric Scoring Engine
    Focus: Consistency + Learning Trend + Emotional Stability
    """

    @staticmethod
    def calculate_confidence_score(history_df: pd.DataFrame) -> float:
        """
        Confidence Score =
        40% Consistency + 30% Mistake Reduction + 30% Effort Stability
        """

        # Safety check
        if history_df is None or history_df.empty or len(history_df) < 2:
            return 50.0  # Neutral baseline confidence

        df = history_df.copy()
