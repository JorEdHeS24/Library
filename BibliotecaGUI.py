import tkinter as tk
from tkinter import ttk, messagebox
from Libro import Libro
from Listas import ListaSimple, ListaDoble, ListaCircular

class BibliotecaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Biblioteca")
        self.root.geometry("800x600")
        
        # Inicializar las listas
        self.lista_simple = ListaSimple()
        self.lista_doble = ListaDoble()
        self.lista_circular = ListaCircular()
        
        self.crear_interfaz()

        
    def crear_interfaz(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Frame para agregar libros
        add_frame = ttk.LabelFrame(main_frame, text="Agregar Libro", padding="5")
        add_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Campos de entrada
        ttk.Label(add_frame, text="Título:").grid(row=0, column=0, sticky=tk.W)
        self.titulo_var = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.titulo_var).grid(row=0, column=1, sticky=(tk.W, tk.E))
        
        ttk.Label(add_frame, text="Autor:").grid(row=1, column=0, sticky=tk.W)
        self.autor_var = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.autor_var).grid(row=1, column=1, sticky=(tk.W, tk.E))
        
        ttk.Label(add_frame, text="Año:").grid(row=2, column=0, sticky=tk.W)
        self.año_var = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.año_var).grid(row=2, column=1, sticky=(tk.W, tk.E))
        
        # Botón para agregar
        ttk.Button(add_frame, text="Agregar Libro", command=self.agregar_libro).grid(row=3, column=0, columnspan=2, pady=5)
        
        # Frame para buscar libros
        search_frame = ttk.LabelFrame(main_frame, text="Buscar Libro", padding="5")
        search_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        self.search_var = tk.StringVar()
        ttk.Entry(search_frame, textvariable=self.search_var).grid(row=0, column=0, sticky=(tk.W, tk.E))
        ttk.Button(search_frame, text="Buscar", command=self.buscar_libro).grid(row=0, column=1, padx=5)
        ttk.Button(search_frame, text="Mostrar Todos", command=self.mostrar_todos).grid(row=0, column=2, padx=5)
        
        # Notebook para mostrar las diferentes listas
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Pestañas para cada tipo de lista
        self.simple_frame = ttk.Frame(self.notebook)
        self.doble_frame = ttk.Frame(self.notebook)
        self.circular_frame = ttk.Frame(self.notebook)
        
        self.notebook.add(self.simple_frame, text="Lista Simple")
        self.notebook.add(self.doble_frame, text="Lista Doble")
        self.notebook.add(self.circular_frame, text="Lista Circular")
        
        # Treeviews para mostrar los libros
        self.crear_treeview(self.simple_frame, "simple")
        self.crear_treeview(self.doble_frame, "doble")
        self.crear_treeview(self.circular_frame, "circular")
        
    def crear_treeview(self, parent, tipo):
        tree = ttk.Treeview(parent, columns=("Título", "Autor", "Año"), show="headings")
        tree.heading("Título", text="Título")
        tree.heading("Autor", text="Autor")
        tree.heading("Año", text="Año")
        
        scrollbar = ttk.Scrollbar(parent, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Botón para eliminar
        ttk.Button(parent, text="Eliminar Seleccionado", 
                  command=lambda: self.eliminar_libro(tipo, tree)).grid(row=1, column=0, pady=5)
        
        setattr(self, f"tree_{tipo}", tree)
        
    def agregar_libro(self):
        titulo = self.titulo_var.get().strip()
        autor = self.autor_var.get().strip()
        año = self.año_var.get().strip()
        
        if not all([titulo, autor, año]):
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
            
        try:
            año = int(año)
        except ValueError:
            messagebox.showerror("Error", "El año debe ser un número")
            return
            
        libro = Libro(titulo, autor, año)
        
        # Agregar a todas las listas
        self.lista_simple.agregar(libro)
        self.lista_doble.agregar(libro)
        self.lista_circular.agregar(libro)
        
        # Actualizar las vistas
        self.actualizar_vistas()
        
        # Limpiar campos
        self.titulo_var.set("")
        self.autor_var.set("")
        self.año_var.set("")
        
        messagebox.showinfo("Éxito", "Libro agregado correctamente")
        
    def buscar_libro(self):
        titulo = self.search_var.get().strip()
        if not titulo:
            messagebox.showerror("Error", "Ingrese un título para buscar")
            return
            
        # Limpiar las tablas
        self.limpiar_tablas()
        
        # Buscar y mostrar resultados en cada lista
        self.mostrar_resultados_busqueda(self.lista_simple.mostrar(), "simple", titulo)
        self.mostrar_resultados_busqueda(self.lista_doble.mostrar(), "doble", titulo)
        self.mostrar_resultados_busqueda(self.lista_circular.mostrar(), "circular", titulo)
        
    def mostrar_resultados_busqueda(self, libros, tipo_lista, titulo_busqueda):
        tree = getattr(self, f"tree_{tipo_lista}")
        encontrado = False
        
        for libro in libros:
            if titulo_busqueda.lower() in libro.get_titulo().lower():
                tree.insert("", tk.END, values=(
                    libro.get_titulo(),
                    libro.get_autor(),
                    libro.get_año()
                ))
                encontrado = True
                
        if not encontrado:
            messagebox.showinfo("Búsqueda", f"No se encontraron resultados en la Lista {tipo_lista.capitalize()}")
            
    def mostrar_todos(self):
        self.actualizar_vistas()
        self.search_var.set("")
        
    def limpiar_tablas(self):
        for tipo in ["simple", "doble", "circular"]:
            tree = getattr(self, f"tree_{tipo}")
            for item in tree.get_children():
                tree.delete(item)
        
    def eliminar_libro(self, tipo_lista, tree):
        seleccion = tree.selection()
        if not seleccion:
            messagebox.showerror("Error", "Seleccione un libro para eliminar")
            return
            
        titulo = tree.item(seleccion[0])['values'][0]
        
        # Eliminar de todas las listas
        self.lista_simple.eliminar(titulo)
        self.lista_doble.eliminar(titulo)
        self.lista_circular.eliminar(titulo)
        
        # Actualizar las vistas
        self.actualizar_vistas()
        
        messagebox.showinfo("Éxito", "Libro eliminado correctamente")
        
    def actualizar_vistas(self):
        # Actualizar Treeview de Lista Simple
        for item in self.tree_simple.get_children():
            self.tree_simple.delete(item)
        for libro in self.lista_simple.mostrar():
            self.tree_simple.insert("", tk.END, values=(libro.get_titulo(), libro.get_autor(), libro.get_año()))
            
        # Actualizar Treeview de Lista Doble
        for item in self.tree_doble.get_children():
            self.tree_doble.delete(item)
        for libro in self.lista_doble.mostrar():
            self.tree_doble.insert("", tk.END, values=(libro.get_titulo(), libro.get_autor(), libro.get_año()))
            
        # Actualizar Treeview de Lista Circular
        for item in self.tree_circular.get_children():
            self.tree_circular.delete(item)
        for libro in self.lista_circular.mostrar():
            self.tree_circular.insert("", tk.END, values=(libro.get_titulo(), libro.get_autor(), libro.get_año()))

if __name__ == "__main__":
    root = tk.Tk()
    app = BibliotecaGUI(root)
    root.mainloop() 