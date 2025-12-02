
#1
preco = int(input('digite o preco'))
if preco < 50:
    print('barato')
elif preco >= 50 and preco <=199:
    print('medio')
elif preco >=200:
    print('caro')

#2
quantidade = 8
peso_por_pacote = 500
consumo_diario = 35
consumo_mensal = consumo_diario * quantidade
quantidade_total = quantidade * peso_por_pacote
print('ao final do mes irá sobrar:',quantidade_total - consumo_mensal )

#3
servicos = ['consultoria', 'manutencao', 'suporte', 'treinamento', 'limpeza']
lista_premium = ['cosultoria', 'treinamento']
lista_basico = ['manutencao', 'suporte']
lista_terceirizado = ['outros']

for lista_premium in servicos:
    #esqueci como continua...
.

#4
produto = int(input('digite o codigo de um roduto'))

produtos = {
    101: 'caderno',
    102: 'caneta',
    103: 'lápis',
    104: 'marca-texto',
    105: 'borracha',
}

if produto in produtos:
    print('o seu produto é:', produtos)
else: 
    print('codigo invalido')

#5 
investimento = 30000
juros_mensais = 0.10
numeros_meses = 5
#nao cosnegui continuar...

