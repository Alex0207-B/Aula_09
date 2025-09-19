#Tratando erros  - Estrutura Try Exception

# contador = 1
# resultado = 0

# while contador <=3:
#     try:
#         n1 = int(input('Informe o número: '))
#         n2 = int(input('Informe o número: '))
#         resultado = n1 / n2

#     except ZeroDivisionError:
#         print('Não é possível dividir por Zero.')
#     except ValueError:
#         print('Informe somente números.')

#     print(f'O resultado foi: {resultado}')
#     contador += 1


#Exemplo 02

contador = 1
resultado = 0

while contador <=3:
    try:
        n1 = int(input('Informe o número: '))
        print('='*30)
        n2 = int(input('Informe o número: '))
        resultado = n1 / n2
        print('='*30)

    except ZeroDivisionError:
        print('Não é possível dividir por Zero.')
    except ValueError:
        print('Informe somente números.')

    else:
        print(resultado)
        contador += 1
        print('='*30)

    finally:
        print('Operação finalizada')
        print('='*30)