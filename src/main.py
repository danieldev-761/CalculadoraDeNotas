def ProgramaCalculadoraPromedio():
    materia= []
    notas= []
    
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
                        asignatura.append(materia)
                        
                        cantidad_notas= int(input("Ingrese la cantidad de notas a promediar: "))
                        
                        
                        promedio= calcularPromedio()
                        
                        print(f'''
                            ESTUDIANTE         ASIGNATURA           NOTAS            PROMEDIO FINAL
                            
                            {nombre}           {asignatura}        {notas}          {promedio}
                            

                            '''
                            
                        )
                        
                        
                        i= 0
                        for i in range(cantidad_notas):
                            nota= float(input("Ingresa {i}° nota: "))
                            nota.append(notas)
                        
                            i+=1
                            
                        
                        
                        
                    case 2:
                        print("¡Gracias por usar nuestro programa! Vuelva pronto")
                        break
                        
        except ValueError:
            print("Error: Campos con valores erróneos")
            
            
            
            
def calcularPromedio(notas, cantidad_notas):
    promedio= sum(notas)/cantidad_notas
    return promedio
    