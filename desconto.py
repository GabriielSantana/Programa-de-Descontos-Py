print('Programa de descontos!\n')


produto = float(input('Digite o valor do produto:' ))


desconto = produto - (produto * 10 / 100)
acrescimo = produto + (produto * 15 / 100)


pagamento = int(input('\nEscolha a forma de pagamento:\n1 - À vista com desconto de 10%\n2 - Parcelado com 15% de acréscimo\n3 - Porcentagem manual\nDigite o número desejado para a forma de pagamento: '))

if pagamento == 1:
    print('\nO valor do produto ficou R${:.2f} '.format(desconto))
elif pagamento == 2:
    print('\nO valor do produto ficou R${:.2f} '.format(acrescimo))
elif pagamento == 3:
    
    manual = int(input('\nVocê deseja dar desconto ou adicionar margem?\n1 - Desconto\n2 - Margem de Venda\nDigite o número de acordo com o que deseja:'))
    
    if manual == 1:
        descmanual = float(input('\nDigite a porcentagem de desconto:'))
        descresul = produto - (produto * descmanual / 100)
        print('\nO valor do produto ficou R${:.2f} '.format(descresul))
    elif manual == 2:
        margmanual = float(input('\nDigite a porcentagem de margem:'))
        margresul = produto + (produto * margmanual / 100)
        print('\nO valor do produto ficou R${:.2f} '.format(margresul))
else:
    print('\nOpção de pagamento inválida!')