import pandas as pd
import random

class GoalEngine:
    """
    Daily Micro-Goal Engine
    Focus: Small wins, low pressure, emotional safety
    """

    def __init__(self):
        # Simulated syllabus (can be replaced with real syllabus later)
        self.syllabus = ["Algebra", "Calculus", "Probability", "Mechanics", "Optics"]

    def generate_daily_goals(self, student_performance: pd.DataFrame):
        """
        Goal Strategy:
        1. One weak-area revision (confidence recovery)
        2. One low-pressure practice (no timer)
        3. One habit-building task (consistency)
        """

        if student_performance is None or student_performance.empty:
            # Safe fallback goals (first-time user)
            return [
                {
                    "task": "Lightly review yesterday’s notes",
                    "duration": "15 mins",
                    "type": "Revision"
                },
                {
                    "task": "Solve 1 easy question (no pressure)",
                    "duration": "15 mins",
                    "type": "Practice"
                }
            ]

        goals = []

        df = student_performance.copy()

        # Ensure numeric safety
        df['score'] = pd.to_numeric(df['score'], errors='coerce').fillna(0)

        # -------------------------
        # GOAL 1: WEAK AREA REVISION
        # -------------------------
        weak_topic = (
            df.groupby('topic')['score']
            .mean()
            .sort_values()
            .index[0]
        )

        goals.append({
            "task": f"Review 3 key formulas from {weak_topic}",
            "duration": "15 mins",
            "type": "Revision",
            "why": "Selected due to lower recent performance"
        })

        # -------------------------
        # GOAL 2: LOW-PRESSURE PRACTICE
        # -------------------------
        practice_topic = random.choice(self.syllabus)

        goals.append({
            "task": f"Solve 2 medium questions from {practice_topic} (no timer)",
            "duration": "20 mins",
            "type": "Practice",
            "why": "Practice without time pressure reduces anxiety"
        })

        # -------------------------
        # GOAL 3: HABIT BUILDING
        # -------------------------
        goals.append({
            "task": "Quickly scan today's class notes",
            "duration": "10 mins",
            "type": "Consistency",
            "why": "Supports daily study habit without cognitive load"
        })

        # Return only 2–3 goals as per requirement
        return goals[:3]
