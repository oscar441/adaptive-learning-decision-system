# Adaptive Learning Decision System (Rule-Based Prototype)

## Overview

This project implements a **rule-based adaptive learning decision system** that simulates how a Learning Management System (LMS) can support students and instructors using engagement, performance, and behavioral data.

The goal is to demonstrate **interpretable decision logic** commonly used in production EdTech systems **before introducing machine learning models**. The system emphasizes transparency, non-blocking interventions, and human-in-the-loop design.

---

## Objectives

- Model adaptive learning decisions using LMS-style data
- Infer student learning states from behavioral signals
- Recommend automated, non-blocking learning actions
- Detect topic-level learning gaps
- Generate advisory (optional) instructor alerts
- Provide a scalable foundation for future ML integration

---

## Learning States

The system infers a student’s learning state using engagement, performance, and effort indicators:

- **Inactive** – Extended period without platform interaction
- **Frustrated** – Low success rate with high effort
- **Stable** – Consistent progress
- **Confident** – High success with low effort

All states are derived using deterministic, explainable rules.

---

## Automated Student Actions

Each learning state triggers an automated system response:

- Re-engagement with basic exercises
- Reinforcement of prerequisite content
- Advancement to higher difficulty
- Normal learning continuation

**Learning is never blocked.**  
All system recommendations are optional and supportive by design.

---

## Topic-Level Gap Detection

At the topic level, the system identifies potential learning gaps when:

- Average success is below a defined threshold
- Average attempts indicate excessive effort
- Sufficient interaction data is available

When a gap is detected:
- Students receive **optional AI-supported practice recommendations**
- Instructors receive **advisory alerts only**

No action is enforced on either side.

---

## Example Output

Instructor alert distribution from a simulated run:

```text
NO_ACTION                        671
OPTIONAL_SUPPORT_RECOMMENDED      39
