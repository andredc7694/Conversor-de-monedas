def conversor():
    print("=== Conversor de Monedas ===")
    soles = float(input("Ingrese cantidad en soles: "))
    opcion = input("Convertir a (USD/EUR): ").upper()
    if opcion == "USD":
        print(f"{soles} soles = {soles/3.8:.2f} dólares")
    elif opcion == "EUR":
        print(f"{soles} soles = {soles/4.1:.2f} euros")
    else:
        print("Moneda no válida.")

if __name__ == "__main__":
    conversor()
