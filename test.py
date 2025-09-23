def duplicar(numero):
  return numero * 2

 

numeros =[1,2,3,4]
numeros_duplicados = []

 

for num in numeros:
  resultado = duplicar(num)
  numeros_duplicados.append(resultado)

 
class Persona:  
    """Modela una persona."""  
    def __init__(self, nombre, edad):  
        """Inicializador de la clase `Persona`. 
 
           :Parameters: 
             - `nombre`: Nombre de la persona. 
             - `edad`: Edad de la persona. 
        """  
  
        self.nombre = nombre  
        self.edad = edad  
        self.mostrar_nombre() 

#help(Persona)
print(Persona.__doc__)
#print(numeros_duplicados)