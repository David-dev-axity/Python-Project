from src.user_retry import retry
from src.user_batch import dividir_en_lotes
import random

######################################################
# Simulamos la carga de usuarios con posibilidad de fallo decorador de reintentos

#@retry(intentos=3, delay=2)
#def cargar_usuarios_simulado():
    # Simulamos fallo aleatorio
 #   if random.choice([True, False]):
  #      raise ValueError("Error al cargar usuarios")
   # return ["Ana", "Luis", "Carlos"]
   # 
   # print(cargar_usuarios_simulado())

######################################################
# Simulamos una lista de usuarios generado por lotes

#usuarios = ["Ana", "Luis", "Carlos", "Marta", "Pedro", "Sofía"]

#for lote in dividir_en_lotes(usuarios, 2):
#    print("Procesando lote:", lote)

####################################################
# Simulamos una lista de usuarios generado por lotes

from src.user_timer import medir_tiempo
from src.user_batch import dividir_en_lotes

usuarios = list(range(1000000))

with medir_tiempo("Procesamiento de usuarios"):
    for lote in dividir_en_lotes(usuarios, 100000):
        sum(lote)