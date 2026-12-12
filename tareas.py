tareas = []

def agregar(titulo):
    tareas.append({"titulo": titulo, "hecha": False})

def listar():
    for i, t in enumerate(tareas, 1):
        marca = "x" if t["hecha"] else " "
        print(f"[{marca}] {i}. {t['titulo']}")


def completar(n):
    tareas[n - 1]["hecha"] = True


if __name__ == "__main__":
    agregar("Comprar pan")
    agregar("Estudiar Git y GitHub")
    completar(1)
    listar()
# comentario provisorio
