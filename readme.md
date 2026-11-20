# Abalone Classification using Support Vector Machine

This project trains a Support Vector Classifier (SVC) to predict an abalone's sex from its physical measurements. It is a small scikit-learn classification exercise that combines a basic dataset inspection, one exploratory chart, model training, and accuracy evaluation.

## Objective

Predict the `Sex` label (`M`, `F`, or `I`) using the measurements supplied in `abalone.csv`.

## Dataset

The repository includes `abalone.csv`. The script reads these columns:

- `Sex` — classification target
- `Length`, `Diameter`, `Height`
- `Whole weight`, `Shucked weight`, `Viscera weight`, `Shell weight`
- `Rings`

The script also groups records by `Rings` and plots the sum of `Diameter` for each group.

## Implementation

The workflow in `svm_implementation.py` is:

1. Load the CSV with pandas and print the dataframe information.
2. Create a bar chart of summed diameter by ring count.
3. Use all columns except `Sex` as model features.
4. Split the data with `train_test_split(random_state=15)`; the test size is scikit-learn's default.
5. Fit `sklearn.svm.SVC`.
6. Predict the test labels and print accuracy.

No feature scaling, hyperparameter search, or cross-validation is currently implemented.

## Technology

- Python
- pandas
- NumPy
- Matplotlib
- scikit-learn

## Run locally

```bash
git clone https://github.com/KARTHIKEYAN-GHOST/Abalone_Classification_using_SupportVectorMachine.git
cd Abalone_Classification_using_SupportVectorMachine

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pandas numpy matplotlib scikit-learn
python svm_implementation.py
```

The script currently loads the dataset from `/content/abalone.csv`, which is a Google Colab path. For local execution, change that line to:

```python
df = pd.read_csv("abalone.csv")
```

## Output

The program displays the exploratory bar chart and prints the SVC accuracy on the held-out test set.

## Current limitations

- The script does not scale the numerical features. SVM models can be sensitive to feature scale, so a `StandardScaler` inside a scikit-learn `Pipeline` is a useful next improvement.
- The script reports accuracy only; a confusion matrix and per-class precision/recall would provide a more complete evaluation.
- The displayed accuracy depends on the split and installed scikit-learn version.
