# Abalone Classification using Support Vector Machine

This project demonstrates the use of a **Support Vector Machine (SVM)** classifier to predict the biological sex of abalones based on their physical measurements.

The project focuses on basic data exploration, visualization, model training, and evaluation using accuracy as a metric.

---

## Objective

To classify the **sex of an abalone** (`Male`, `Female`, or `Infant`) using numerical features such as length, diameter, weight, and ring count.

---

## Dataset

- **File:** `abalone.csv`
- **Target Column:** `Sex`

### Features Used
- Length  
- Diameter  
- Height  
- Whole weight  
- Shucked weight  
- Viscera weight  
- Shell weight  
- Rings  

---

## Workflow

1. Load and inspect the dataset
2. Perform basic exploratory analysis
3. Visualize total diameter grouped by number of rings
4. Split data into training and testing sets
5. Train an SVM classifier
6. Evaluate model performance using accuracy

---

## Model Details

- **Algorithm:** Support Vector Classifier (SVC)
- **Library:** Scikit-learn
- **Train/Test Split:** Default (random_state = 15)
- **Evaluation Metric:** Accuracy score

---

## Visualization

A bar chart is generated showing the **sum of abalone diameters grouped by ring count**, providing a simple exploratory view of the dataset.

---

## How to Run

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-folder>
