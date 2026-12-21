import random
with open('recorde.txt', 'r') as recorde:
   melhor_recorde= int(recorde.read())
print(f'Melhor recorde: Acertou com {melhor_recorde} tentativas')
numero = int(random.randint(1, 100))
resposta= int(input("Um número aleatório foi gerado! Tente adivinhar! "))
tentativas = int (1)
while (resposta != numero):
    if (resposta > numero):
        resposta = int(input("Errou, chuta mais baixo. "))
    if(resposta < numero):
     resposta= int(input("Errou, chuta mais alto. ")) 
    tentativas = tentativas + 1
print("Pabens pasou")
print(f'Você acertou com um total de {tentativas} tentativas')
if (tentativas < melhor_recorde):
    tentativas = str(tentativas)
    with open('recorde.txt', 'w') as recorde: 
     recorde.write(tentativas)
    print(f'Há um novo recorde! Acertou com {tentativas} tentativas')