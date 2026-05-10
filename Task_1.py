import requests

class APIRestClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, endpoint):
        url = f"{self.base_url}{endpoint}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Помилка GET-запиту: {e}")
            return None

    def post(self, endpoint, data):
        url = f"{self.base_url}{endpoint}"
        try:
            response = requests.post(url, json=data)
            if response.status_code == 201:
                return response.json()
            else:
                print(f"Неочікуваний статус-код: {response.status_code}")
                return None
        except requests.exceptions.RequestException as e:
            print(f"Помилка POST-запиту: {e}")
            return None


if __name__ == "__main__":
    client = APIRestClient("https://jsonplaceholder.typicode.com")
    
    print("--- Тестування методу GET ---")
    posts = client.get("/posts")
    if posts:
        print(posts[0])
        print(posts[1])
        
    print("\n--- Тестування методу POST ---")
    new_post_data = {
        "title": "Звіт з лабораторної роботи №6",
        "body": "Реалізація клієнт-серверної взаємодії",
        "userId": 99
    }
    created_post = client.post("/posts", new_post_data)
    if created_post:
        print(created_post)