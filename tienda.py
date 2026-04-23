stock_zapatillas = 10

def comprar_zapatillas(cantidad):
    global stock_zapatillas
    if cantidad > stock_zapatillas:
        print("Error: No hay suficiente stock")
        return False

    stock_zapatillas = stock_zapatillas - 1  # BUG INTENCIONADO
    print(f"Compra exitosa. Quedan {stock_zapatillas} zapatillas.")
    return True
