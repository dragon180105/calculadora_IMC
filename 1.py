def main():
# DADOS:


    nome = input('DIGITE SEU NOME:')
    altura = float(input('DIGITE SUA ALTURA:')) /100
    peso  = float(input('DIGITE SEU PESO:'))



    # INFORMAÇÕES DO PACIENTE:

    print('================================')

    print('paciente:\n',nome )
    print('\nPeso:', peso,'Kg')

    print('Altura: ',altura)

    print('================================')

    # ================
    # CALCULO DO IMC:
    # ================
    imc= peso/(altura**2)


    if imc<18.5:print (f'{nome} está Abaixo do peso!!') 
    elif imc <24.9: print (f'{nome} está com o Peso normal')
    elif imc <29.9:print (f' {nome} está acima do peso!!!')
    else :print(f'{nome} está obeso!!!!!!')

    print('================================')

while True:
        main()
        reniciar= input( 'REINICIAR? (S/N):')
        if  reniciar == 's': 
         continue
        
        elif  reniciar =='S':
            continue

        else:break
         

    



      
 