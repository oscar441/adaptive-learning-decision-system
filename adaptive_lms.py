"""
Adaptive Learning Decision System
---------------------------------
Rule-based prototype simulating adaptive decision logic in an LMS.

Author: Oscar Salgado
Role Target: Machine Learning Engineer / Data Scientist

This system demonstrates interpretable decision-making using
engagement, performance, and behavioral signals, serving as a
foundation for future ML-based adaptive systems.
"""

import pandas as pd
import numpy as np


# -------------------------------
# Configuration Thresholds
# -------------------------------

INACTIVITY_DAYS_THRESHOLD = 7
LOW_SUCCESS_THRESHOLD = 0.5
HIGH_SUCCESS_THRESHOLD = 0.8
HIGH_ATTEMPT_THRESHOLD = 5
MIN_INTERACTIONS_FOR_TOPIC = 10


# -------------------------------
# Learning State Inference
# -------------------------------

def infer_learning_state(row):
    """
    Infers a student's learning state using interpretable rules.

    Parameters:
        row (pd.Series): Student interaction metrics

    Returns:
        str: Learning state
    """
    if row["days_since_last_activity"] > INACTIVITY_DAYS_THRESHOLD:
        return "INACTIVE"

    if row["success_rate"] < LOW_SUCCESS_THRESHOLD and row["avg_attempts"] > HIGH_ATTEMPT_THRESHOLD:
        return "FRUSTRATED"

    if row["success_rate"] >= HIGH_SUCCESS_THRESHOLD and row["avg_attempts"] <= 2:
        return "CONFIDENT"

    return "STABLE"


# -------------------------------
# Adaptive Student Action
# -------------------------------

def recommend_student_action(learning_state):
    """
    Maps learning states to non-blocking adaptive actions.
    """
    actions = {
        "INACTIVE": "Re-engage with introductory exercises",
        "FRUSTRATED": "Recommend prerequisite reinforcement",
        "STABLE": "Continue current learning path",
        "CONFIDENT": "Offer advanced or enrichment content",
    }
    return actions.get(learning_state, "No action")


# -------------------------------
# Topic-Level Gap Detection
# -------------------------------

def detect_topic_gap(topic_df):
    """
    Detects potential learning gaps at the topic level.

    Parameters:
        topic_df (pd.DataFrame): Topic interaction data

    Returns:
        str: Instructor advisory status
    """
    if len(topic_df) < MIN_INTERACTIONS_FOR_TOPIC:
        return "NO_ACTION"

    avg_success = topic_df["success_rate"].mean()
    avg_attempts = topic_df["avg_attempts"].mean()

    if avg_success < LOW_SUCCESS_THRESHOLD and avg_attempts > HIGH_ATTEMPT_THRESHOLD:
        return "OPTIONAL_SUPPORT_RECOMMENDED"

    return "NO_ACTION"


# -------------------------------
# Simulated Dataset Generator
# -------------------------------

def generate_mock_data(n_students=1000, n_topics=5):
    """
    Generates synthetic LMS interaction data.
    """
    data = []

    for student_id in range(n_students):
        for topic_id in range(n_topics):
            data.append({
                "student_id": student_id,
                "topic_id": topic_id,
                "days_since_last_activity": np.random.randint(0, 15),
                "success_rate": np.random.uniform(0.3, 1.0),
                "avg_attempts": np.random.randint(1, 8)
            })

    return pd.DataFrame(data)


# -------------------------------
# Main Pipeline
# -------------------------------

def main():
    # Generate mock LMS data
    df = generate_mock_data()

    # Infer learning state per student-topic interaction
    df["learning_state"] = df.apply(infer_learning_state, axis=1)
    df["student_action"] = df["learning_state"].apply(recommend_student_action)

    # Topic-level instructor alerts
    instructor_alerts = (
        df.groupby("topic_id")
        .apply(detect_topic_gap)
        .value_counts()
    )

    print("\nInstructor Alert Distribution:\n")
    print(instructor_alerts)


if __name__ == "__main__":
    main()
