total = 0 
gastos =[]

while True:
    print('--- GESTOR DE GASTOS---')
    print('1. Agregar gasto')
    print('2. Ver gastos')
    print('3. Ver total')
    print('4. Salir ')
    
    menu = input('elija una opcion: ')
    
    if menu == '1':
        gasto = float(input('Cuánto gasto? : '))
        gastos.append(gasto)
        
    elif menu == '2':
        for gasto in gastos:
            print(gasto)
            
    elif menu == '3':
        total = 0
        for gasto in gastos: 
            total = total + gasto
            
        print('..........')
        print(f'El total de gastos es:{total}')
        
    elif menu == '4':
        break