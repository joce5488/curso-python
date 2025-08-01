def evaluar_numero(numero):
    if numero > 12:
        return "El numero ingresado es 12"
    elif numero == 5:
        return "Se ha ingresado un comodin"
    elif numero % 2 == 0:
        return "El numero ingresado es par"
    else:
        print("El numero ingresado es impar")
        
def main():
    print("=== Ingresa un numero ===")
    while True:
        entrada = int("ingrese el numero a evaluar (o escriba  'salir' para terminar): ")
        if entrada.lower() == "salir":
        print("programa finalizado.")
        break
    try:
        numero = int(entrada)
        resultado = evaluar_numero(numero)
        print(resultado)
    except ValueError:
        print("Error: Ingrese un numero valido.")
