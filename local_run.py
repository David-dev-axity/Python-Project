from src.processor import cargar_usuarios, procesar_usuarios
from src.exceptions import ArchivoInvalidoError


def main():
    try:
        usuarios = cargar_usuarios("data/usuarios.json")
        adultos, menores = procesar_usuarios(usuarios)

        print("Adultos:", adultos)
        print("Menores:", menores)

    except ArchivoInvalidoError as e:
        print(f"Error crítico: {e}")


if __name__ == "__main__":
    main()