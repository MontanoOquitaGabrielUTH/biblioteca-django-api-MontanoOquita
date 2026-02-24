import requests
from django.conf import settings

class GoogleBooksAPI:
    BASE_URL = 'https://www.googleapis.com/books/v1/volumes'
    
    def __init__(self):
        self.api_key = settings.GOOGLE_BOOKS_API_KEY
    
    def buscar_libros(self, query, max_results=10):
        """Buscar libros en Google Books"""
        params = {
            'q': query,
            'maxResults': max_results,
            'key': self.api_key
        }
        
        try:
            response = requests.get(self.BASE_URL, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error al consultar Google Books API: {e}")
            return None
    
    def obtener_libro_por_id(self, book_id):
        """Obtener detalles de un libro específico"""
        url = f"{self.BASE_URL}/{book_id}"
        params = {'key': self.api_key}
        
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error al obtener libro: {e}")
            return None