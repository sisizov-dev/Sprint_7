BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"

def create_courier(payload):
    return requests.post(f"{BASE_URL}/courier", data=payload)

def login_courier(payload):
    return requests.post(f"{BASE_URL}/courier/login", data=payload)

def create_order(payload):
    return requests.post(f"{BASE_URL}/orders", data=payload)

def get_orders():
    return requests.get(f"{BASE_URL}/orders")