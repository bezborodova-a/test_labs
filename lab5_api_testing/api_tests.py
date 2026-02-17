import requests
import json

print(" ЗАПУСК АВТОТЕСТОВ API")
print("=" * 60)

class JSONPlaceholderTests:
    BASE_URL = "https://jsonplaceholder.typicode.com"
    
    def test_get_post(self):
        """Тест GET запроса"""
        print("\n ТЕСТ 1: GET /posts/1")
        
        response = requests.get(f"{self.BASE_URL}/posts/1")
        

        assert response.status_code == 200, f"Код: {response.status_code}, ожидался 200"
        print(f" Status: {response.status_code}")
        
        data = response.json()
        

        required_fields = ['userId', 'id', 'title', 'body']
        for field in required_fields:
            assert field in data, f"Нет поля {field}"
        
        print(f" Все поля присутствуют: {', '.join(required_fields)}")
        print(f" ID поста: {data['id']}")
        print(f" Заголовок: {data['title'][:30]}...")
        
        return True
    
    def test_create_post(self):
        """Тест POST запроса"""
        print("\n ТЕСТ 2: POST /posts")
        
        new_post = {
            "title": "Python Auto Test Post",
            "body": "This post was created by Python automated test",
            "userId": 1
        }
        
        response = requests.post(f"{self.BASE_URL}/posts", json=new_post)
        
        assert response.status_code == 201, f"Код: {response.status_code}, ожидался 201"
        print(f" Status: {response.status_code} (Created)")
        
        data = response.json()
        

        assert data['title'] == new_post['title'], "Заголовок не совпадает"
        assert data['body'] == new_post['body'], "Текст не совпадает"
        assert data['userId'] == new_post['userId'], "UserId не совпадает"
        assert data['id'] > 100, f"ID должен быть > 100, получен {data['id']}"
        
        print(f" Пост создан успешно!")
        print(f" Новый ID: {data['id']}")
        print(f" Заголовок: {data['title']}")
        
        return True
    
    def test_update_post(self):
        """Тест PUT запроса"""
        print("\n ТЕСТ 3: PUT /posts/1")
        
        updated_post = {
            "id": 1,
            "title": "UPDATED VIA PYTHON",
            "body": "This post was updated by Python test",
            "userId": 1
        }
        
        response = requests.put(f"{self.BASE_URL}/posts/1", json=updated_post)
        
        assert response.status_code == 200, f"Код: {response.status_code}, ожидался 200"
        print(f" Status: {response.status_code}")
        
        data = response.json()
        

        assert data['title'] == updated_post['title'], "Заголовок не обновлен"
        assert data['body'] == updated_post['body'], "Текст не обновлен"
        assert data['id'] == 1, f"ID должен остаться 1, получен {data['id']}"
        
        print(f"Пост обновлен!")
        print(f"Новый заголовок: {data['title']}")
        
        return True
    
    def test_delete_post(self):
        """Тест DELETE запроса"""
        print("\n ТЕСТ 4: DELETE /posts/1")
        
        response = requests.delete(f"{self.BASE_URL}/posts/1")
        
        # DELETE возвращает 200 или 204
        assert response.status_code in [200, 204], f"Код: {response.status_code}"
        print(f" Status: {response.status_code}")
        print("Пост удален (симуляция)")
        
        return True


def main():
    tester = JSONPlaceholderTests()
    
    results = []
    
    try:
        results.append(("GET Post", tester.test_get_post()))
    except Exception as e:
        results.append(("GET Post", f" Ошибка: {e}"))
    
    try:
        results.append(("POST Create", tester.test_create_post()))
    except Exception as e:
        results.append(("POST Create", f" Ошибка: {e}"))
    
    try:
        results.append(("PUT Update", tester.test_update_post()))
    except Exception as e:
        results.append(("PUT Update", f" Ошибка: {e}"))
    
    try:
        results.append(("DELETE", tester.test_delete_post()))
    except Exception as e:
        results.append(("DELETE", f" Ошибка: {e}"))
    
   
    print("\n" + "=" * 60)
    print("ИТОГОВЫЕ РЕЗУЛЬТАТЫ:")
    print("=" * 60)
    
    passed = 0
    for test_name, result in results:
        if result == True:
            print(f" {test_name}: ПРОЙДЕН")
            passed += 1
        else:
            print(f" {test_name}: {result}")
    
    print(f"\n Всего тестов: {len(results)}")
    print(f" Пройдено: {passed}")
    print(f" Не пройдено: {len(results) - passed}")
    print("=" * 60)

if __name__ == "__main__":
    main() 