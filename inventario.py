
inventario=[]
while True:

     try:
      
         nombre = str(input('ingrese el nombre del producto: '))
         if nombre.strip() == '' or nombre.isdigit() or nombre.startswith(('+','-')):
              
              raise ValueError('error')
         break 
     except ValueError:
         print(f'ingrese dato valido')

#-------------------------------------------------ex
while True:
     
     try:
          precio = float(input('Ingrese el precio del producto: '))
          if precio < 0:
           raise ValueError('error')
          break
     except ValueError:
          
          print('ingrese dato valido')

#-------------------------------------------------

while True:
     try:
          cantidad = int(input(' ingrese cantidad del producto: '))
          if cantidad < 0:
     
           raise ValueError('error')
          break
     except ValueError:
          print('Ingrese dato valido')

costo_total = precio * cantidad
print(f'{nombre} / {precio} / {cantidad} / {costo_total}')

print('------------------------INVENTARIO ACTUALIZADO--------------------------')

inventario.append(f' Producto: {nombre}  | Catidad: {cantidad}  | Valor unitario: {precio} | Total: {costo_total}')

print(inventario)
print('------------------------------------------------------------------------')
