import httpx

class Auth:
    def __init__(self, host: str):
        self.host = host
        self.client = httpx.Client(base_url=host)

    def register(self, fullname: str, email: str, password: str):
        request = self.client.post(url="/auth/register", data={"fullname": fullname, "email": email, "password": password})
        return request

    def verify(self, token: str, code: int):
        request = self.client.post(url="/auth/verify", data={"token": token, "code": code})
        return request

    def resend_verification_code(self, email: str):
        request = self.client.post(url="/auth/resend-verification-code", data={"email": email})
        return request

    def refresh(self, refresh_token: str):
        request = self.client.post(url="/auth/refresh", data={"refresh_token": refresh_token})
        return request

    def login(self, email: str, password: str):
        request = self.client.post(url="/auth/login", data={"email": email, "password": password})
        return request