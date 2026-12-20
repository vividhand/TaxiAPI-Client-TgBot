import httpx

class Users:
    def __init__(self, host, access_token: str):
        self.host = host
        self.client = httpx.Client(base_url=host)
        self.client.headers.update({"Authorization": f"Bearer {access_token}"})

    def me(self):
        request = self.client.get(url="users/me")
        return request

    def get_free_driver(self):
        requests = self.client.get(url="/users/get-free-driver")
        return requests

    def create_new_order(self, driver_email: str, location: str):
        request = self.client.post(url="/users/create-new-order", data={"driver_email": driver_email, "location": location})
        return request

    def add_review(self, driver_email: str, order_id: int, text: str):
        request = self.client.post(url="/users/add-review", data={"driver_email": driver_email, "order_id": order_id, "text": text})
        return request

    def my_reviews(self):
        requests = self.client.get(url="/users/my-reviews")
        return requests