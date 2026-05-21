def classificar(nota):          #Função pra classificar o aluno com base na nota

    if nota >= 7:               #Se for maior ou igual a 7, é aprovado
        return ("Aprovado")     #Retorna o valor Aprovado 

    elif nota >= 5:             #Se for maior ou igual a 5, tá em recuperação
        return ("Recuperação")  #Retorna o valor Recuperação

    else:                       #caso nenhuma das opções se apliquem
        return ("Reprovado")    #Retorna o valor Reprovado



def calcular_media(alunos):     #Função pra calcular a média dos alunos

    soma = 0                    #Variavel pra armazenar a soma das notas, o valor vai ser atribuido depois

    for aluno in alunos:        #Passa por cada aluno na lista de alunos
        soma += aluno["nota"]   #Soma a nota do aluno atual

    media = soma / len(alunos)  #Calcula a media, dividindo pela quantidade de alunos, sabe a quantidade de alunos pela função len

    return media                #Retorna a média, já calculada


alunos = []                     #Lista vazia, pra poder armazenar os alunos cadastradoos

aprovados = 0                   #Variavel para ver quantos foram aprovados
recuperacao = 0                 #Variavel para ver quantos estão de recuperação
reprovados = 0                  #Variavel pra ver quantos estão reprovados

continuar = "s"                 #Variavel para controlar o looping do cadastro

while continuar == "s":         #Enquato "S" ainda for digitado, continue
    Nome = input("Digite o nome do Aluno: ")                                #Pedindo o nome do aluno

    while True:                                                             #Enquanto while ainda for verdade
        try:                                                                #Tente
         Idade = int(input("Digite sua idade: "))                           #Tente converter o valor digitado pra inteiro

         if Idade <=0:                                                      #Se idade for menor ou igual a 0
             print("Idade invalida, Número deve ser maior que 0!")          #Mostre para o usuario numero invalido

         else:                                                              #Se não
            break                                                           #Pare o looping

        except:                                                             #Se o try não funcionar 
                 print("Digite apenas Números inteiros!")                   #mostre para o usuario digitar apenas numeros inteiros
    while True:                                                             #Enquanto while ainda for verdade
         try:                                                               #Tente
             Nota = float(input("Qual foi a nota do Aluno?: "))             #Pede a nota do aluno
             if Nota <0 or Nota >10:                                        #Se nota for menor ou igual a 0, ou maior que 10
                 print("A nota do Aluno deve ser um número entre 1 a 10")   #Mostre para o usuario que a nota deve ser entre 1 e 10

             else:                                                          #se não
                 break                                                      #Pare o looping

         except:                                                            #Se o try não funcionar
             print("Apenas números podem ser digitados!")                   #Mostre para o usuraio só numero pode ser digitado
 

    aluno = {                                                               #Criando um diconario para alunos
        "nome" : Nome,                                                      #Recebe o nome digitado
        "idade" : Idade,                                                    #Recebe a idade digitada
        "nota" : Nota,                                                      #Rerece a nota digitada
    }                                                                       #fecha o dicionario

    alunos.append(aluno)                                                    #Adiciona o dicionario na lista de alunos

    continuar = input("Deseja cadastrar outro aluno? (s/n): ").lower()      #Pegunta pro usuario se ele cadastrar outro aluno
    if continuar == "n":
        #Se o usuario digitar "n"
      print ("--- Lista Geral ---")                                         #Mostre lista geral

    maior = alunos[0]                                                       #Define inicialmente o aluno com maior nota
    menor = alunos[0]                                                       #Define inicialmente o aluno com menor nota

for aluno in alunos:                                                        #Percorre todos alunos cadastrados
    situacao = classificar(aluno["nota"])                                   #Chama a função lá em cima para saber a situação do aluno

    if situacao == "Aprovado":                                              #Se situação for igual a Aprovado
       aprovados += 1                                                       #Adiciona um nos aprovados

    elif situacao == "Recuperação":                                         #Se a situação for igual a recuperação
        recuperacao += 1                                                    #Adiciona um em recuperação

    else:                                                                   #caso contrario
         reprovados += 1                                                    #Adiciona um nos reprovados

    if aluno["nota"] > maior["nota"]:                                       #Se a nota do aluno, é maior que a maior nota registrada

     maior = aluno                                                          #Atualiza o aluno com maior nota


    if aluno["nota"] < menor["nota"]:                                       #Se a nota do aluno, é menor que a menor nota

     menor = aluno                                                          #Atualiza o aluno com menor nota

    print(f"Aluno: {aluno['nome']} | "                                      #Mostra o nome do aluno atual
       f"Idade {aluno['idade']} | "                                         #Mostra a idade do aluno atual
       f"Nota {aluno['nota']} | "                                           #Mostra a nota do aluno atual
       f"situacao: {situacao}")                                             #Mostra a situação do aluno atual

media = calcular_media(alunos)                                              #Chama a função lá em cima para calcular a media da sala

print(f"\nMédia da turma: {media}")                                         #Mostra para o usuario a media da turma

print(f"Aprovados: {aprovados}")                                            #Mostra a quantidade de aprovados
print(f"Recuperação: {recuperacao}")                                        #Mostra a quantidade de alunos em recuperação
print(f"Reprovados: {reprovados}")                                          #mostra a quantidade de reprovads

print(f"\nAluno com maior nota: {maior['nome']} - {maior['nota']}")         #Mostra aluno com maior nota
print(f"Aluno com menor nota: {menor['nome']} - {menor['nota']}")           #Mostra aluno com menor nota