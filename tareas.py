tareas = []

def agregar(titulo):
    tareas.append({"titulo": titulo, "hecha": False})

def listar():
    for i, t in enumerate(tareas, 1):
        marca = "x" if t["hecha"] else " "
        print(f"[{marca}] {i}. {t['titulo']}")

if __name__ == "__main__":
    agregar("Comprar pan")
    agregar("Estudiar Git y GitHub")
    listar()
