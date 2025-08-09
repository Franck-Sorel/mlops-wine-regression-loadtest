from locust import HttpUser, task, between

class APIUser(HttpUser):
    wait_time = between(1, 5)

    @task
    def predict(self):
        headers = {'Content-Type': 'application/json'}
        data = {'features': [[7.4, 0.7]]}
        self.client.post("/predict", json=data, headers=headers)
