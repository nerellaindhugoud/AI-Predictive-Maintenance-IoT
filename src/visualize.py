import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix
import seaborn as sns

def plot_results(y_test, preds):

    cm = confusion_matrix(y_test, preds)

    sns.heatmap(cm, annot=True)

    plt.title("Failure Prediction Confusion Matrix")

    plt.savefig("images/confusion_matrix.png")

    plt.show()