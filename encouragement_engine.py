import pandas as pd

class EncouragementEngine:
    """
    Encouragement & Feedback Engine
    Focus: Emotional safety, effort validation, explainability
    """

    @staticmethod
    def get_message(
        history_df: pd.DataFrame,
        confidence_score: float,
        anxiety_level: str
    ):
        """
        Generates empathetic, non-judgmental feedback
        Priority order:
        1. Anxiety state
        2. Consistency streak
        3. Confidence trend
        4. Default reassurance
        """

        # Safety check
        if history_df is None or history_df.empty:
            return {
                "message": "Getting started is already progress. Take it one step at a time.",
                "reason": "No historical data available."
            }

        # -------------------------
        # 1. HIGH ANXIETY (TOP PRIORITY)
        # -------------------------
        if "High" in anxiety_level:
            return {
                "message": (
                    "It's okay to slow down today. "
                    "Even one small task is meaningful progress."
                ),
                "reason": (
                    "High anxiety detected due to repeated mistakes "
                    "or topic overload patterns."
                )
            }

        # -------------------------
        # 2. CONSISTENCY STREAK
        # -------------------------
        recent_activity = history_df['active'].tail(5).fillna(0)
        streak = int(recent_activity.sum())

        if streak >= 3:
            return {
                "message": (
                    f"You’ve shown up {streak} days in a row. "
                    "Consistency like this builds confidence naturally."
                ),
                "reason": "Triggered by sustained activity over the last few days."
            }

        # -------------------------
        # 3. CONFIDENCE IMPROVEMENT
        # -------------------------
        if confidence_score >= 70:
            return {
                "message": (
                    "Your confidence is steadily growing. "
                    "Trust the habits you’re building."
                ),
                "reason": "Confidence score crossed a positive readiness threshold."
            }

        # -------------------------
        # 4. DEFAULT SUPPORTIVE MESSAGE
        # -------------------------
        return {
            "message": (
                "Progress isn’t about perfection. "
                "Showing up today is enough."
            ),
            "reason": "General reassurance to encourage continued engagement."
        }
