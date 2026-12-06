from locust import HttpUser, between, task


class PracticeUser(HttpUser):
    wait_time = between(0.5, 1.5)

    @task(7)
    def list_items(self):
        self.client.get("/items", name="GET /items")

    @task(3)
    def view_item(self):
        self.client.get("/items/42", name="GET /items/[id]")