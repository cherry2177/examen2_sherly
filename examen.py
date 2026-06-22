#examen unidad 2
#Sistemas para registrar las ventas del día y generar un reporte de comisiones a sus vendedores



monto_deventa = 0
if monto_deventa < 500:
 comision = 0.03
if monto_deventa > 500 < 1999.99:
 comision = 0.05
if monto_deventa > 2000 > 4999.99:
 comision = 0.08
if monto_deventa > 5000:
 comision = 0.12


 print("=== SISTEMA DE COMISIONES ===")
monto_deventa = (input("¿Cuántas ventas vas a registrar?: "))

vendedor = []
print("--- venta 1 ---")
nombre = input(f"nombre del vendedor: ")
print(input("monto_de_la_venta: "))

print("--- venta 2 ---")
nombre = input(f"nombre del vendedor: ")
print(input("monto_de_la_venta: "))

print("--- venta 3 ---")
nombre = input(f"nombre del vendedor: ")
print(input("monto_de_la_venta: "))

print("=== Reporte de comisiones ===")
print("Vendedor    monto     comisión%    Comisión$")
print("--------------------------------")
print(vendedor)


print("--------------------------------")
print("Total de ventas: ")
print("Total de comisiones: ")
print("Mejor vendedor del día: ")
