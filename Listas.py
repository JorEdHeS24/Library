class NodoSimple:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class NodoDoble:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None

class NodoCircular:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ListaSimple:
    def __init__(self):
        self.cabeza = None
        
    def agregar(self, libro):
        nuevo_nodo = NodoSimple(libro)
        if not self.cabeza:
            self.cabeza = nuevo_nodo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo_nodo
            
    def buscar(self, titulo):
        actual = self.cabeza
        while actual:
            if actual.dato.get_titulo().lower() == titulo.lower():
                return actual.dato
            actual = actual.siguiente
        return None
        
    def eliminar(self, titulo):
        if not self.cabeza:
            return False
            
        if self.cabeza.dato.get_titulo().lower() == titulo.lower():
            self.cabeza = self.cabeza.siguiente
            return True
            
        actual = self.cabeza
        while actual.siguiente:
            if actual.siguiente.dato.get_titulo().lower() == titulo.lower():
                actual.siguiente = actual.siguiente.siguiente
                return True
            actual = actual.siguiente
        return False
        
    def mostrar(self):
        libros = []
        actual = self.cabeza
        while actual:
            libros.append(actual.dato)
            actual = actual.siguiente
        return libros

class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        
    def agregar(self, libro):
        nuevo_nodo = NodoDoble(libro)
        if not self.cabeza:
            self.cabeza = nuevo_nodo
            self.cola = nuevo_nodo
        else:
            actual = self.cabeza
            while actual and actual.dato.get_titulo().lower() < libro.get_titulo().lower():
                actual = actual.siguiente
                
            if not actual:  # Insertar al final
                nuevo_nodo.anterior = self.cola
                self.cola.siguiente = nuevo_nodo
                self.cola = nuevo_nodo
            elif actual == self.cabeza:  # Insertar al inicio
                nuevo_nodo.siguiente = self.cabeza
                self.cabeza.anterior = nuevo_nodo
                self.cabeza = nuevo_nodo
            else:  # Insertar en medio
                nuevo_nodo.siguiente = actual
                nuevo_nodo.anterior = actual.anterior
                actual.anterior.siguiente = nuevo_nodo
                actual.anterior = nuevo_nodo
                
    def buscar(self, titulo):
        actual = self.cabeza
        while actual:
            if actual.dato.get_titulo().lower() == titulo.lower():
                return actual.dato
            actual = actual.siguiente
        return None
        
    def eliminar(self, titulo):
        if not self.cabeza:
            return False
            
        actual = self.cabeza
        while actual:
            if actual.dato.get_titulo().lower() == titulo.lower():
                if actual == self.cabeza:
                    self.cabeza = actual.siguiente
                    if self.cabeza:
                        self.cabeza.anterior = None
                elif actual == self.cola:
                    self.cola = actual.anterior
                    self.cola.siguiente = None
                else:
                    actual.anterior.siguiente = actual.siguiente
                    actual.siguiente.anterior = actual.anterior
                return True
            actual = actual.siguiente
        return False
        
    def mostrar(self):
        libros = []
        actual = self.cabeza
        while actual:
            libros.append(actual.dato)
            actual = actual.siguiente
        return libros

class ListaCircular:
    def __init__(self):
        self.cabeza = None
        
    def agregar(self, libro):
        nuevo_nodo = NodoCircular(libro)
        if not self.cabeza:
            self.cabeza = nuevo_nodo
            nuevo_nodo.siguiente = nuevo_nodo
        else:
            nuevo_nodo.siguiente = self.cabeza.siguiente
            self.cabeza.siguiente = nuevo_nodo
            self.cabeza = nuevo_nodo
            
    def buscar(self, titulo):
        if not self.cabeza:
            return None
            
        actual = self.cabeza
        while True:
            if actual.dato.get_titulo().lower() == titulo.lower():
                return actual.dato
            actual = actual.siguiente
            if actual == self.cabeza:
                break
        return None
        
    def eliminar(self, titulo):
        if not self.cabeza:
            return False
            
        if self.cabeza.dato.get_titulo().lower() == titulo.lower():
            if self.cabeza == self.cabeza.siguiente:
                self.cabeza = None
            else:
                self.cabeza.siguiente = self.cabeza.siguiente.siguiente
            return True
            
        actual = self.cabeza
        while actual.siguiente != self.cabeza:
            if actual.siguiente.dato.get_titulo().lower() == titulo.lower():
                actual.siguiente = actual.siguiente.siguiente
                return True
            actual = actual.siguiente
        return False
        
    def mostrar(self):
        libros = []
        if not self.cabeza:
            return libros
            
        actual = self.cabeza
        while True:
            libros.append(actual.dato)
            actual = actual.siguiente
            if actual == self.cabeza:
                break
        return libros 