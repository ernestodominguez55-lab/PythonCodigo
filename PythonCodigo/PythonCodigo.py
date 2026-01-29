def sumatoria(num):
    arreglo_numeros = [0] * num
    total = 0
    
    for i in range(num):
        arreglo_numeros[i] = int(input("Por favor Ingrese un numero:\n"))
        total = total + arreglo_numeros[i]
    
    return total

def main():
    print("Ingrese numeros")
    num = 8
    resultado = 0
    resultado = sumatoria(num)
    print("El resultado de la sumatoria es:", resultado)

if __name__ == "__main__":
    main()
