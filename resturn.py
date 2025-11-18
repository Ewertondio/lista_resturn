def soma (a, b):
    return a + b
print(soma(5,60))

def quadrado(x):
    return x * x
print(quadrado(80))

def maior(a, b):
    if a > b:
        return a
    else:
        return b
print(maior(100, 57))

def par(n):
    if n % 2 == 0:
        return True
    else:
        return False
print(par(10))

def media(a, b, c):
    return (a + b + c) / 3
print(media(7, 9, 11))

def area_retangulo(l, h):
    return l * h
print(area_retangulo(8, 20))

def cumprimento(nome):
    return "Olá, " + nome + "!"
print(cumprimento("kowalski"))

def dobro(n):
    return n * 2
print(dobro(50))


def resto_divisao(a, b):
    return a % b
print(resto_divisao(100, 20))

def celsius_para_fahrenheit(c):
    return (c * 9/5) + 32
print(celsius_para_fahrenheit(35))

def hipotenusa(cat1, cat2):
    return (cat1**2 + cat2**2) ** 0.5
print(hipotenusa(2, 3))

def eh_bissexto(ano):
    if ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0):
        return True
    else:
        return False
    print(eh_bissexto(2025))

def fatorial(n):
    resultado = 1
    for i in range(1, n+1):
        resultado *= i
    return resultado
print(fatorial(6))  

def contador_vogais(texto):
    vogais = "AEIOUaeiou"
    total = 0
    for letra in texto:
        if letra in vogais:
            total += 1
    return total
print(contador_vogais("Hoje Programei em Python"))

def soma_lista(lista):
    total = 0
    for num in lista:
        total += num
    return total
print(soma_lista([2, 4, 6, 8, 10]))

def menor_elemento(lista):
    menor = lista[0]
    for num in lista:
        if num < menor:
            menor = num
    return menor
print(menor_elemento([11, 4, 8, 2, 6, 9]))

def reverso(texto):
    return texto[::-1]
print(reverso("pinguin"))

def imc(peso, altura):
    return peso / (altura * altura)
print(imc(65, 1.73))

def contar_palavras(frase):
    palavras = frase.split()
    return len(palavras)
print(contar_palavras("pinguins são muito fofos"))

def eh_primo(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
print(eh_primo(15))

def maior_string(lista):
    maior = lista[0]
    for palavra in lista:
        if len(palavra) > len(maior):
            maior = palavra
    return maior
print(maior_string(["olá", "Python", "kowalski"]))

def soma_pares(lista):
    total = 0
    for num in lista:
        if num % 2 == 0:
            total += num
    return total
print(soma_pares([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))

def filtrar_pares(lista):
    pares = []
    for num in lista:
        if num % 2 == 0:
            pares.append(num)
    return pares
print(filtrar_pares([6, 9, 12, 21, 4]))

def conversor_tempo(minutos):
    horas = minutos // 60
    minutos_restantes = minutos % 60
    return str(horas) + "h " + str(minutos_restantes) + "m"
print(conversor_tempo(246))

def calcular_desconto(valor, porcent):
    desconto = valor * (porcent / 100)
    return valor - desconto
print(calcular_desconto(100, 10))

def media_notas(notas):
    soma = 0
    for n in notas:
        soma+=n
    
    media=soma/len(notas)

    if media >= 7:
        return media, "Aprovado"
    else:
        return media, "Reprovado"
print(media_notas([8, 6, 7]))    

def maior_diferenca(lista):
    maior = max(lista)
    menor = min(lista)
    return maior - menor
print(maior_diferenca([9, 1, 29, 4]))

def palindromo(texto):
    if texto == texto[::-1]:
        return True
    else:
        return False
print(palindromo("papagaio"))

def ocorrencias(texto, letra):
    total = 0
    for l in texto:
        if l == letra:
            total += 1
    return total
print(ocorrencias("maçã", "a"))

def gerar_email(nome, sobrenome):
    return nome.lower() + "." + sobrenome.lower() + "@gmail.com"
print(gerar_email("felipe", "melo"))