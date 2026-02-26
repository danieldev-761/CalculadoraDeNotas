def ProgramaCalculadoraPromedio():
   
    estudiantes= []
    id_actual= 1
    

    
    while True:
        print('''
              --------------- CALCULADORA DE NOTAS ---------------
                1. Calcular promedio de una asignatura
                2. Salir
              --------------------------------------------------\n
              
              
              ''')
        
        try:
            
            opcion= int(input("Ingresa una opción del menú: "))
            
            if 0<opcion<=2:
                
                match opcion:
                    
                    case 1:
                        
                        nombre= str(input("¿Cuál es su nombre? "))
                        asignatura= str(input("Ingrese el nombre de la asignatura: "))
                        cantidad_notas= int(input("Ingrese la cantidad de notas a promediar: "))
                                            
                        notas= []
                        i= 0
                        for i in range(cantidad_notas):
                            nota= float(input(f"Ingresa {i+1}° nota: "))
                            notas.append(nota)
                        
                            i+=1
                            
                            
                        
                        promedio= calcularPromedio(notas, cantidad_notas)
                        
                        estudiante = {
                        "id": id_actual,
                        "nombre": nombre,
                        "asignatura": asignatura,
                        "notas": notas,
                        "promedio": promedio
                    }
                    
                        estudiantes.append(estudiante)
                        id_actual += 1
                            
                        print("\nREGISTROS GUARDADOS:\n")
                        print("ID  | ESTUDIANTE | ASIGNATURA | NOTAS | PROMEDIO")
                        print("--------------------------------------------------")
                            
                        for est in estudiantes:
                                print(f"  {est['id']}  | {est['nombre']} |    {est['asignatura']} |    {est['notas']} |    {est['promedio']}")
                        print("--------------------------------------------------")

                    case 2:
                        print("¡Gracias por usar nuestro programa! Vuelva pronto")
                        break

            else:
                print("Error: Opción no válida")

        except ValueError:
            print("Error: Campos con valores erróneos")
            
            
            
            
def calcularPromedio(notas, cantidad_notas):
    promedio= sum(notas)/cantidad_notas
    return promedio
    

    
ProgramaCalculadoraPromedio()