# 1. Creando la Red. Bayesiana   Funcion "Probabilidades" con 4 variables
probabilidades = {       # valores negativos se asigna un 0 , valores positivos= 1
    "HistorialCompras": {0: 0.7, 1: 0.3},  # 0: No tiene historial, entrega un valor de 0,7  1: Tiene historial valor 0,3
    "TiempoEnElSitio": {0: 0.6, 1: 0.4},   # 0: Poco tiempo, 1: Mucho tiempo
    "ClicóEnPromocion": {0: 0.8, 1: 0.2},  # 0: No clicó, 1: Clicó
    "Compra": {          # *******Variable "Compra" con valores condicionales *********
        (0, 0, 0): 0.1,  # No tiene historial, poco tiempo, no clicó  (Los parametros se basan en la 3 varibles anteriores)
        (0, 0, 1): 0.3,  # No tiene historial, poco tiempo, clicó
        (0, 1, 0): 0.2,  # No tiene historial, mucho tiempo, no clicó
        (0, 1, 1): 0.6,  # No tiene historial, mucho tiempo, clicó
        (1, 0, 0): 0.4,  # Tiene historial, poco tiempo, no clicó
        (1, 0, 1): 0.7,  # Tiene historial, poco tiempo, clicó
        (1, 1, 0): 0.8,  # Tiene historial, mucho tiempo, no clicó
        (1, 1, 1): 0.9   # Tiene historial, mucho tiempo, clicó
    }                     # *****************************************************
}

# 2. Función para calcular la probabilidad conjunta de compra basado: en 3 evidencias "HistorialCompras, TiempoenSitio, Clck.Promo"
def calcular_probabilidad_compra(evidencias):  #Evidencias guarda valores de las variables de FUNCION probabilidad
    historial = evidencias["HistorialCompras"] # y las asigna a una nueva variable "historial" de la funcion calcular.
    tiempo = evidencias["TiempoEnElSitio"]
    promocion = evidencias["ClicóEnPromocion"]

    prob_compra = probabilidades["Compra"][(historial, tiempo, promocion)] #Llamando F "probabilidad", variable "compra"+ parametros 
    prob_no_compra = 1 - prob_compra   #  se asigna un 1 menos valor de prob_compra

    return {"Comprar": prob_compra, "No Comprar": prob_no_compra} # retornando 2 variables de la Func. "calcular_probabilidad"

# 3. Probando el escenario descrito: El cliente tiene historial de compras, pasó poco tiempo en el sitio y hizo clic en promociones
evidencias = {  # Funcion "evidencias" ****************************
    "HistorialCompras": 1,  # Cliente tiene historial de compras
    "TiempoEnElSitio": 0,   # Cliente pasó poco tiempo en el sitio
    "ClicóEnPromocion": 1    # Cliente clicó en promociones
}                 # ***************************************************
# Llamando a la Funcion "calcular_prob_compra y asignando valor en variable "resultados"
resultados = calcular_probabilidad_compra(evidencias)
print("Probabilidades de Compra, según escenario planteado:")
for resultado, probabilidad in resultados.items():  # ?????
    print(f"{resultado}: {probabilidad:.2f}")       # ?????