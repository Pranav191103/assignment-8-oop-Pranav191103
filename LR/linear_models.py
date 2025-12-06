import numpy as np

class LinearRegressionClosedForm:
    def __init__(self, fit_intercept=True, alpha=0.0):
        """
        Closed-form linear regression using the normal equation.
        alpha = L2 regularization strength.
        """
        self.fit_intercept = fit_intercept
        self.alpha = alpha
        self.coef_ = None
        self.intercept_ = None

    def _add_intercept(self, X):
        """Return X with a column of ones for the intercept."""
        return np.hstack([np.ones((X.shape[0], 1)), X])

    def fit(self, X, y):
        """
        Fit the closed-form regression:
        theta = (X^T X + λI)^(-1) X^T y
        """
        X = np.array(X, dtype=float)
        y = np.array(y, dtype=float).reshape(-1,)

        # Add intercept column if needed
        if self.fit_intercept:
            X_ext = self._add_intercept(X)
        else:
            X_ext = X

        # Regularization matrix
        n_features = X_ext.shape[1]
        I = np.eye(n_features)

        # Do NOT penalize intercept
        if self.fit_intercept:
            I[0, 0] = 0

        # Compute parameters
        A = X_ext.T @ X_ext + self.alpha * I
        b = X_ext.T @ y
        theta = np.linalg.solve(A, b)

        # Store parameters
        if self.fit_intercept:
            self.intercept_ = theta[0]
            self.coef_ = theta[1:]
        else:
            self.intercept_ = 0.0
            self.coef_ = theta

        return self

    def predict(self, X):
        """Return predicted values."""
        X = np.array(X, dtype=float)
        return X @ self.coef_ + self.intercept_

    def score(self, X, y):
        """Return R² score."""
        y_pred = self.predict(X)
        ss_res = np.sum((y - y_pred) ** 2)
        ss_tot = np.sum((y - np.mean(y)) ** 2)
        return 1 - ss_res / ss_tot