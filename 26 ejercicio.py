
inventario = {"Arroz": 30, "Frijoles": 25, "Azucar": 40, "Sal": 15, "Aceite": 80}

print("Registro de ventas por producto:")
for producto, stock in inventario.items():
    while True:
        try:
            cantidad = int(input(f"Ingrese la cantidad vendida de {producto} (stock actual: {stock}0.): "))
            if cantidad < 0:
                print("La cantidad no puede ser negativa. Intente de nuevo.")
                continue
            if cantidad > stock:
                print(f"No puede vender más de lo que hay en inventario ({stock}). Intente de nuevo.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor ingrese un número entero.")

    inventario[producto] = stock - cantidad
    print(f"Inventario restante de {producto}: {inventario[producto]}")

print("\nInventario final:")
for producto, stock in inventario.items():
    print(f"- {producto}: {stock}")

