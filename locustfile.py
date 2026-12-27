import random

from locust import HttpUser, between, task


class FactorialUser(HttpUser):
    weight = 3
    wait_time = between(1, 3)

    @task
    def calculate_factorial(self):
        number = random.randint(1, 10)
        self.client.get("/factorial", params={"number": number}, name="/factorial")


class MetricsUser(HttpUser):
    weight = 1
    wait_time = between(1, 3)

    @task
    def consultar_metricas(self):
        self.client.get("http://127.0.0.1:8001/metrics", name="/metrics")
