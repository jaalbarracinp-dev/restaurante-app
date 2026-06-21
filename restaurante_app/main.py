from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear restaurante
restaurante = Restaurante("La Delicia")

# Crear productos
p1 = Producto("Pizza", 5, "comida")
p2 = Producto("Hamburguesa", 4, "comida")
p3 = Producto("Coca Cola", 1, "bebida")

# Crear clientes
c1 = Cliente("Juan Pérez", 18)
c2 = Cliente("María López", 20)

# Agregar al sistema
restaurante.agregar_producto(p1)
restaurante.agregar_producto(p2)
restaurante.agregar_producto(p3)

restaurante.agregar_cliente(c1)
restaurante.agregar_cliente(c2)

# Mostrar datos
restaurante.mostrar_productos()
restaurante.mostrar_clientes()