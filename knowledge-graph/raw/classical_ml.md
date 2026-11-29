# Classical Machine Learning

## Supervised models
- Linear Regression fits a line by minimizing squared error (a Loss Function).
- Logistic Regression models class probabilities with the sigmoid.
- Decision Tree splits data on feature thresholds.
- Random Forest averages many decision trees (bagging) to reduce variance.
- Gradient Boosting (XGBoost, LightGBM) adds trees sequentially, each fitting the previous errors.
- Support Vector Machine (SVM) finds a maximum-margin boundary, using kernels for non-linearity.
- k-Nearest Neighbors (kNN) predicts from the closest training points.
- Naive Bayes applies Bayes' theorem with independence assumptions.

## Unsupervised models
- k-Means Clustering groups points around centroids.
- Principal Component Analysis (PCA) uses Linear Algebra (eigenvectors) for dimensionality reduction.

## Tooling
- Scikit-learn implements most classical models with a unified fit/predict API.
