class numero:
    def __init__ (self, numero):
        self.numero = numero
    def evaluarNumero(self):
        if self.numero & 1:
            print("El numero es impar")
        if self.num == 7:
            print("\nEl numero ingresado es un comodin")
        else:
            print("el numero es par")
            if self.numero == 10:
                print("\nEl numero ingresado es 10")
                
    def sumar(self,numerosasumar):
        return self.numero + numerosasumar

if __name__ == "__main__":
    numeroaevaluar = numero(int(input("ingrese un numero: ")))
    numeroaevaluar.evaluarNumero()
    sumarelizada = numeroaevaluar.sumar(int(input("ingrese un numero: ")))
    print(f"La suma relizada es: {sumarelizada}")
    
    numeroaevaluar = numero(int(input("ingrese un numero: ")))
    numeroaevaluar.evaluarNumero()
    sumarelizada = numeroaevaluar.sumar(int(input("ingrese un numero: ")))
    print(f"La suma relizada es: {sumarelizada2}")
    print("nueva linea")
    
              
    
        
