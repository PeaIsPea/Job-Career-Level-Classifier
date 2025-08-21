# Job Career Level Classifier

This project trains a model to classify `career_level` from job posting
data, using: - TF-IDF for text features - OneHotEncoder for categorical
features - RandomForestClassifier - GridSearchCV for hyperparameter
tuning - SMOTEN for class imbalance handling

``` bash
              precision    recall  f1-score   support

accuracy                               0.76      1615
macro avg          0.52      0.31      0.32      1615
weighted avg       0.75      0.76      0.73      1615

best_params: {'feature_selector__percentile': 5, 'model__criterion': 'gini'}
best_score: 0.7547219376891825
```

## Project Structure

    .
    ├── data
        ├── jobs.ods        # Data is here
    ├── train.py           # Main training code
    ├── app.py             # Run demo
    ├── jobs.ods           # Input dataset
    ├── requirements.txt   # Required Python libraries
    ├── Dockerfile
    └── README.md

## Run locally Training:

Install Python \>= 3.10 and dependencies:

``` bash
pip install -r requirements.txt
python train.py
```

The best model will be saved as:

    best_model.pkl

------------------------------------------------------------------------

## Run Demo:
``` bash
streamlit run app.py
```


## Build & Run with Docker

### 1. Build the image

``` bash
docker build -t job-classifier .
```

### 2. Run the container

If you already copied `jobs.ods` inside the project folder (so it is
included in the image):

``` bash
docker run --rm job-classifier
```

Or mount the dataset from host:

``` bash
docker run --rm -v $(pwd)/jobs.ods:/app/jobs.ods job-classifier
```

### 3. Output

-   The console will print `classification_report`, `best_params_`, and
    `best_score_`
-   The best model is saved inside the container as:

```{=html}
<!-- -->
```
    best_model.pkl

To export it to host machine:

``` bash
docker run --rm -v $(pwd):/app job-classifier
```

Now `best_model.pkl` will appear in the current directory.

------------------------------------------------------------------------

## Phuc

Created using scikit-learn, imbalanced-learn, pandas.
