#lista de 5 productos con precios calcula el total a pagar
productos={"manzana":2000,"banana":1000,"naranja":800}
total_a_pagar=0
for precio in productos.values():
    total_a_pagar+=precio
print("total a pagar:",total_a_pagar)

