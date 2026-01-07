class Libro:
    def __init__(self, titulo, autor, año):
        self.__titulo = titulo
        self.__autor = autor
        self.__año = año
        
    def get_titulo(self):
        return self.__titulo
        
    def get_autor(self):
        return self.__autor
        
    def get_año(self):
        return self.__año
        
    def set_titulo(self, titulo):
        self.__titulo = titulo
        
    def set_autor(self, autor):
        self.__autor = autor
        
    def set_año(self, año):
        self.__año = año
        
    def __str__(self):
        return f"Título: {self.__titulo}, Autor: {self.__autor}, Año: {self.__año}" 