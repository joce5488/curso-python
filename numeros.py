def evaluar_numero(numero):
    if numero > 12:
        return "El numero ingresado es 12"
    elif numero == 5:
        return "Se ha ingresado un comodin"
    elif numero % 2 == 0:
        return "El numero ingresado es par"
    else:
        return "El numero ingresado es impar"
    
def main():
    entrada = int(input("Ingrese un numero: "))
    resultado = evaluar_numero(entrada)
    print(resultado)
    
if __name__ == "__main__":
    main()
