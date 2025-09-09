from locust import HttpUser, task, constant_pacing, LoadTestShape

class CargaUser(HttpUser):
    host = "https://apiv2-test.coordinadora.com"
    wait_time = constant_pacing(10)

    @task
    def consultar_guia(self):
        self.client.get("/guias/cm-guias-consultas-ms/guia/99020012725",
                        headers={"Accept": "application/json"},
                        name="/guia/:id")



class CargaShape(LoadTestShape):
    """
    Prueba de Carga:
    - Usuarios simultáneos: 20
    - Frecuencia global: ~2 req/s (por pacing de 10 s/usuario)
    - Duración: 60 s
    """
    stages = [
        {"duration": 60, "users": 20, "spawn_rate": 20},  
    ]

    def tick(self):
        t = self.get_run_time()
        if t >= self.stages[-1]["duration"]:
            return None
        stage = self.stages[0]
        return (stage["users"], stage["spawn_rate"])
