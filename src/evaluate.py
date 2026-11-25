# Metrics shared by the notebooks.
from sklearn.metrics import accuracy_score, roc_auc_score


# Print AUC and accuracy (threshold 0.5) and return P(tumor) for every sample.
def evaluate(model, X, y, name):
    p = model.predict_proba(X)[:, 1]
    print(name)
    print(f"  AUC: {roc_auc_score(y, p):.3f}")
    print(f"  accuracy: {accuracy_score(y, p > 0.5):.3f}")
    return p
