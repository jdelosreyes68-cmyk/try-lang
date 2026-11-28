import pandas as pd

# Aggregate values below are transcribed from the manuscript summary.
CONSTRUCTS = pd.DataFrame({
    "Construct": ["Awareness", "Attitude", "Behavior", "Participation"],
    "Mean score": [3.81, 3.63, 3.46, 3.74]
})
CLUSTERS = pd.DataFrame({
    "Behavioral segment": ["Active Conservationists", "Emerging Participants", "Passive Bystanders"],
    "Respondents": [37, 35, 87],
    "Percentage": [23.27, 22.01, 54.72],
    "Composite score": [3.74, 3.64, 3.63]
})
MODELS = pd.DataFrame({
    "Model": ["Decision Tree", "Random Forest", "Naive Bayes"],
    "Accuracy": [0.625, 0.5938, 0.4688],
    "AUC": [0.6599, 0.6457, 0.5445]
})
FEATURES = pd.DataFrame({
    "Feature": ["Participation Score", "Attitude Score", "Awareness Score",
                "Behavior Score", "Distance (<1 km)", "Education (High School)"],
    "Importance": [0.1829, 0.1709, 0.1042, 0.0987, 0.0295, 0.0293]
})
CORRELATIONS = pd.DataFrame({
    "Relationship": ["Awareness – Participation", "Behavior – Participation",
                     "Attitude – Participation"],
    "Correlation": [0.404, 0.275, 0.062]
})
DEMOGRAPHICS = pd.DataFrame({
    "Profile indicator": ["Age 18–25", "Female respondents", "More than 10 km from marsh",
                          "Within marsh area", "High school education", "College education"],
    "Reported result": ["80 respondents", "49.1%", "118 respondents",
                        "8 respondents", "61 respondents", "48 respondents"]
})
TESTS = pd.DataFrame({
    "Factor": ["Occupation", "Distance", "Age", "Education", "Gender"],
    "p-value": [0.0076, 0.0005, 0.873, 0.7724, 0.3034],
    "Result": ["Significant", "Significant", "Not significant", "Not significant", "Not significant"]
})
DECISION_TREE_METRICS = {"Precision": 0.6842, "Recall": 0.6842, "F1-score": 0.6842}
