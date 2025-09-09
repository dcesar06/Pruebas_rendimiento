from locust import HttpUser, task, constant_pacing, LoadTestShape

class ApiUser(HttpUser):
    host = "https://apiv2-test.coordinadora.com"
    wait_time = constant_pacing(1)

    @task
    def consultar_guia(self):
        self.client.get("/guias/cm-guias-consultas-ms/guia/99020012725")


class StressShape(LoadTestShape):
    """
    Escenario de estrés:
    - Inicia con 100 usuarios
    - Incrementa +50 cada 15 segundos
    - Dura 60 segundos en total
    """
    stages = [
        {"duration": 15, "users": 100, "spawn_rate": 50},
        {"duration": 30, "users": 150, "spawn_rate": 50},
        {"duration": 45, "users": 200, "spawn_rate": 50}
    ]

    def tick(self):
        run_time = self.get_run_time()
        for stage in self.stages:
            if run_time < stage["duration"]:
                return (stage["users"], stage["spawn_rate"])
        return None
