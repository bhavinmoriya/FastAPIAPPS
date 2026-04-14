from fastapi import FastAPI
import numpy as np

def log_pi_beta(beta, X, y, sigma=1.0):
    return -0.5 * np.sum((y - X @ beta)**2) / sigma**2 - 0.5 * np.sum(beta**2)

def grad_log_pi_beta(beta, X, y, sigma=1.0):
    return (X.T @ (y - X @ beta)) / sigma**2 - beta

def hmc_regression(X, y, n_samples=2000, eps=0.01, L=20):
    d = X.shape[1]
    beta = np.zeros(d)
    samples = []

    for _ in range(n_samples):
        p = np.random.randn(d)
        beta_new = beta.copy()
        p_new = p.copy()

        # Leapfrog
        p_new += 0.5 * eps * grad_log_pi_beta(beta_new, X, y)
        for _ in range(L):
            beta_new += eps * p_new
            if _ != L - 1:
                p_new += eps * grad_log_pi_beta(beta_new, X, y)
        p_new += 0.5 * eps * grad_log_pi_beta(beta_new, X, y)

        # Accept/reject
        H_current = -log_pi_beta(beta, X, y) + 0.5 * np.sum(p**2)
        H_new = -log_pi_beta(beta_new, X, y) + 0.5 * np.sum(p_new**2)

        if np.random.rand() < np.exp(H_current - H_new):
            beta = beta_new

        samples.append(beta.copy())

    return np.array(samples)

import numpy as np

# Target: standard normal
def log_pi(x):
    return -0.5 * x**2

def grad_log_pi(x):
    return -x

def hmc(n_samples=2000, eps=0.1, L=10):
    samples = []
    x = np.random.randn()

    for _ in range(n_samples):
        p = np.random.randn()
        x_new = x
        p_new = p

        # Leapfrog
        p_new += 0.5 * eps * grad_log_pi(x_new)
        for _ in range(L):
            x_new += eps * p_new
            if _ != L - 1:
                p_new += eps * grad_log_pi(x_new)
        p_new += 0.5 * eps * grad_log_pi(x_new)

        # Metropolis correction
        current_H = -log_pi(x) + 0.5 * p**2
        proposed_H = -log_pi(x_new) + 0.5 * p_new**2

        if np.random.rand() < np.exp(current_H - proposed_H):
            x = x_new

        samples.append(x)

    return np.array(samples)
        
app = FastAPI()

@app.post("/hmc")
def run_hmc(n_samples: int = 1000):
    samples = hmc(n_samples=n_samples)
    return {"mean": float(np.mean(samples)),
            "std": float(np.std(samples))}

@app.post("/bayesian_regression")
def bayesian_regression():
    # fake data
    X = np.random.randn(100, 2)
    true_beta = np.array([2.0, -1.0])
    y = X @ true_beta + np.random.randn(100)

    samples = hmc_regression(X, y)

    return {
        "beta_mean": samples.mean(axis=0).tolist(),
        "beta_std": samples.std(axis=0).tolist()
    }
