# Automated CI/CD Pipeline for AI Application Deployment

This project implements a complete, end-to-end CI/CD pipeline for an AI-based web application (Fake News Detection). It uses Python, scikit-learn, Flask, Docker, and GitHub Actions.

## Architecture

1.  **Frontend**: A simple, modern HTML/CSS/JS user interface that collects text from the user and makes asynchronous HTTP requests (Fetch API) to the backend.
2.  **Backend**: A Flask REST API that exposes a `/predict` endpoint. It receives the text payload, loads the trained Machine Learning model, performs prediction, and returns the result.
3.  **AI Module**: A Scikit-Learn based machine learning pipeline containing a TF-IDF Vectorizer and a Multinomial Naive Bayes classifier. It is trained on a sample dataset and serialized into a `.pkl` file.
4.  **DevOps & CI/CD**:
    *   **Containerization**: Docker is used to containerize the application for consistent deployments across environments.
    *   **CI/CD Pipeline**: GitHub Actions are configured to automatically trigger upon pushing to the `main` branch. It sets up the environment, installs dependencies, runs linting/tests, and can trigger auto-deployment.

## Workflow of CI/CD Pipeline

The `.github/workflows/ci-cd.yml` file automates the software delivery process:
1.  **Checkout Code**: Retrieves the latest code from the repository.
2.  **Setup Environment**: Configures the runner with Python 3.10.
3.  **Install Dependencies**: Installs packages listed in `requirements.txt` and testing tools (`pytest`, `flake8`).
4.  **Linting**: Analyzes the code using `flake8` to catch syntax errors or style issues early.
5.  **Model Training (Test Mode)**: Generates the necessary model files (`.pkl`) needed for tests to pass.
6.  **Run Tests**: Executes unit tests using `pytest` to ensure backend logic and API endpoints function correctly.
7.  **Deployment (Optional Auto-trigger)**: If tests pass, a webhook can be triggered to automatically notify a hosting platform (like Render or Vercel) to pull the latest image and deploy.

## Setup Instructions (Local Development)

Follow these steps to run the application locally.

### Prerequisites
*   Python 3.10+ installed
*   Git installed

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd <repo-name>
```

### 2. Create a Virtual Environment and Install Dependencies
```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate
# Activate it (Mac/Linux)
# source venv/bin/activate

# Install dependencies
pip install -r app/requirements.txt
```

### 3. Train the Model
Before running the server, you need to generate the machine learning model.
```bash
python model_training/train_model.py
```
*This will read `sample_dataset.csv`, train the model, and save `app/model.pkl`.*

### 4. Run the Application
```bash
cd app
python app.py
```
Open your browser and navigate to: `http://localhost:5000`

## Deployment Instructions

### Deploying the Backend on Render (Free Tier)
1.  Push this entire repository to GitHub.
2.  Go to [Render.com](https://render.com/) and sign up/log in.
3.  Click "New +" -> "Web Service".
4.  Connect your GitHub repository.
5.  **Settings**:
    *   **Runtime**: Docker (Render will automatically detect the `Dockerfile` at the root).
    *   **Root Directory**: Leave blank (root).
6.  Click **Create Web Service**. Render will automatically build the Docker image and deploy it.
7.  **(Optional CI/CD Hook)**: Once created, go to the service settings, find the **Deploy Hook**, and copy the URL. Go to your GitHub repository Settings -> Secrets and variables -> Actions -> New repository secret. Name it `RENDER_DEPLOY_HOOK` and paste the URL. This will enable GitHub Actions to trigger Render auto-deployments.

### Deploying Frontend on Vercel (Optional)
Currently, the frontend is served by the Flask app itself for simplicity. If you wanted to separate them, you would deploy the `app/templates` and `app/static` files to Vercel and change the API fetch URL in `script.js` to point to your deployed Render URL.

## Viva Prep (Short Definitions)

*   **What is CI/CD?**: Continuous Integration (automating code testing on every push) and Continuous Deployment (automating release to production).
*   **What does GitHub Actions do?**: It runs our CI/CD pipeline. It provides virtual servers to automatically test and build our code based on the rules we set in `.github/workflows/`.
*   **Why use Docker?**: Docker creates a "container" that packages the application and its dependencies together. This ensures it runs the exact same way on your laptop as it does on the cloud server ("it works on my machine" problem solved).
*   **What ML Model did you use?**: Multinomial Naive Bayes with TF-IDF vectorization. TF-IDF converts text into numbers (based on word frequencies), and Naive Bayes is a simple probability-based classifier well-suited for text classification.
*   **What is Flask?**: A lightweight Python web framework used to create the backend REST API that handles predictions.

## Key Features & Benefits
*   **Automated Testing**: Guarantees new code doesn't break existing functionality before deployment.
*   **Containerized**: Highly portable and scalable deployment using Docker.
*   **Separation of Concerns**: Clear distinction between the ML script, the API backend, and the UI frontend.
*   **Production-Ready**: Uses `gunicorn` in the Dockerfile, which is an enterprise-grade WSGI server for Python.
