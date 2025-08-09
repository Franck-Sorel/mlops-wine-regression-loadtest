# MLOps Wine Regression Load Test

This project is a demonstration of MLOps best practices for a machine learning regression task. The goal is to predict the quality of wine based on its chemical properties. The project includes a simple model, a Flask API to serve the model, and the necessary configurations for deployment and testing.

## Table of Contents

- [Project Overview](#project-overview)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
- [Usage](#usage)
  - [Training the Model](#training-the-model)
  - [Running the API](#running-the-api)
  - [Running with Docker](#running-with-docker)
- [Testing](#testing)
  - [Unit Tests](#unit-tests)
  - [Load Tests](#load-tests)
- [Dataset](#dataset)
- [Tools and Technologies](#tools-and-technologies)

## Project Overview

This repository is structured to be a template for MLOps projects. It includes:
- A simple machine learning model for regression.
- A Flask API to serve the model.
- A `Dockerfile` for containerization.
- Unit tests for the API.
- Placeholder for load tests.
- A clear and organized project structure.

## Project Structure

The project is organized into the following directories:

```
.
├── Dockerfile
├── README.md
├── data
├── models
├── notebooks
├── requirements.txt
├── src
│   ├── app.py
│   ├── predict.py
│   └── train.py
└── tests
    └── test_api.py
```

- **`data/`**: This directory is intended for storing the dataset. By default, the training script uses a dummy dataset, but it can be modified to use a real one (e.g., the Wine Quality dataset from UCI).
- **`models/`**: The trained machine learning model is saved here.
- **`notebooks/`**: This directory is for Jupyter notebooks, which are useful for exploratory data analysis (EDA).
- **`src/`**: This directory contains all the source code for the project.
  - **`app.py`**: A Flask application that exposes a `/predict` endpoint.
  - **`train.py`**: A script to train the machine learning model.
  - **`predict.py`**: A script with functions to load the model and make predictions.
- **`tests/`**: This directory contains all the tests.
  - **`test_api.py`**: Unit tests for the Flask API.
- **`Dockerfile`**: This file defines the Docker image for the application, making it easy to deploy.
- **`requirements.txt`**: This file lists the Python dependencies for the project.

## Getting Started

### Prerequisites

Before you begin, ensure you have the following installed:
- [Python 3.8+](https://www.python.org/downloads/)
- [pip](https://pip.pypa.io/en/stable/installation/)
- [Docker](https://docs.docker.com/get-docker/) (optional, for containerized deployment)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/mlops-wine-regression-loadtest.git
   cd mlops-wine-regression-loadtest
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Training the Model

To train the model, run the `train.py` script from the root of the project:

```bash
python src/train.py
```

This will train a simple linear regression model and save it as `models/model.pkl`.

### Running the API

To run the Flask API server, use `gunicorn`:

```bash
gunicorn -b 0.0.0.0:5000 src.app:app
```

The API will be available at `http://localhost:5000`. You can send a POST request to the `/predict` endpoint to get a prediction.

Example using `curl`:
```bash
curl -X POST -H "Content-Type: application/json" --data '{"features": [[7.4, 0.7]]}' http://localhost:5000/predict
```

### Running with Docker

You can also build and run the application using Docker.

1. **Build the Docker image:**
   ```bash
   docker build -t wine-regression-api .
   ```

2. **Run the Docker container:**
   ```bash
   docker run -p 5000:5000 wine-regression-api
   ```

The API will be accessible at `http://localhost:5000` on your host machine.

## Testing

### Unit Tests

To run the unit tests, use `pytest`:

```bash
pytest
```

This will discover and run the tests in the `tests/` directory.

### Load Tests

This project is set up to use [Locust](https://locust.io/) for load testing. To run a load test, you would typically create a `locustfile.py` that defines user behavior.

Here is an example `locustfile.py`:

```python
# tests/locustfile.py
from locust import HttpUser, task, between

class APIUser(HttpUser):
    wait_time = between(1, 5)

    @task
    def predict(self):
        headers = {'Content-Type': 'application/json'}
        data = {'features': [[7.4, 0.7]]}
        self.client.post("/predict", json=data, headers=headers)
```

To run the load test, use the `locust` command:

```bash
locust -f tests/locustfile.py --host http://localhost:5000
```

Then, open your browser to `http://localhost:8089` to start the test and see the results.

## Dataset

This project is designed to work with the [Wine Quality Dataset](https://archive.ics.uci.edu/ml/datasets/wine+quality) from the UCI Machine Learning Repository. You can download the dataset and place it in the `data/` directory. The `train.py` script can be modified to use this dataset.

## Tools and Technologies

- [Python](https://www.python.org/): The primary programming language.
- [Flask](https://flask.palletsprojects.com/): A lightweight web framework for the API.
- [Gunicorn](https://gunicorn.org/): A Python WSGI HTTP Server for UNIX.
- [Scikit-learn](https://scikit-learn.org/): A machine learning library for Python.
- [Pandas](https://pandas.pydata.org/): A data analysis and manipulation library.
- [Locust](https://locust.io/): An open-source load testing tool.
- [Docker](https://www.docker.com/): A platform for developing, shipping, and running applications in containers.
- [Pytest](https://docs.pytest.org/): A framework for writing and running tests.
