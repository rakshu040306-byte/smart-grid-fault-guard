import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def build_and_train_model():
    np.random.seed(42)
    
    # Generate 500 realistic sensor samples: [Voltage (V), Current (A)]
    # Class 0: Normal (225V-235V, 8A-16A)
    v_norm = np.random.uniform(225, 235, 200)
    i_norm = np.random.uniform(8, 16, 200)
    y_norm = np.zeros(200)

    # Class 1: Short Circuit (15V-65V severe dip, 75A-110A spike)
    v_short = np.random.uniform(15, 65, 150)
    i_short = np.random.uniform(75, 110, 150)
    y_short = np.ones(150)

    # Class 2: Overload (195V-218V sag, 38A-60A high current)
    v_over = np.random.uniform(195, 218, 150)
    i_over = np.random.uniform(38, 60, 150)
    y_over = np.full(150, 2)

    X = np.column_stack((
        np.concatenate([v_norm, v_short, v_over]),
        np.concatenate([i_norm, i_short, i_over])
    ))
    y = np.concatenate([y_norm, y_short, y_over])

    # Split into 80% training and 20% testing to measure real accuracy
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X_train, y_train)

    acc = round(accuracy_score(y_test, model.predict(X_test)) * 100, 1)
    return model, acc

def classify_grid_state(model, voltage, current):
    sample = np.array([(voltage, current)])
    pred = int(model.predict(sample)[0])
    confidence = round(max(model.predict_proba(sample)[0]) * 100, 1)
    labels = {
        0: "Normal Load Baseline",
        1: "Line-to-Ground Short Circuit",
        2: "Overload / Current Spike"
    }
    return pred, f"{labels[pred]} ({confidence}% conf.)"
