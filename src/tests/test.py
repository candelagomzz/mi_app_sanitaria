from src.repositories.pacientes_repo import obtener_pacientes

pacientes = obtener_pacientes()

for p in pacientes:
    print(p)