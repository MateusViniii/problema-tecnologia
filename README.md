# problema-tecnologia
Trabalho para obtenção de nota P3 na matéria de fundamentos da computação!
Problema: gerenciamneto de senha 

nome dos estudantes:Mateus Vinicius Santos Farias,Ruan Lucas Lopes do Nascimento,Werick Gabriel Marinho Veras,Marcus Vinicius Mesquita Pereira Rocha

instituição: Universidade Federal Do Maranhão - UFMA
Descrição do problema: Dificuldade no gerencimaneto de senhas como por exemplo de bancos,contas de sites, etc..

Fundamnetos utilizdaos :Variáveis,dados,estrutura condicionais,estrutura de repetição, lista, dicionário entrada e saída de dados operadroes lógicos

solução: Criação de um sistema que administra e organiza as senhas 

Etapa 1 – Compreensão do problema
Gerencimaneto de senhas : O problema identificado é a dificuldade de criar, 
armazenar e organizar senhas de diferentes contas e plataformas 

1.1 - Quem será beneficiado?
Pessoas que utilizam aparelhos célular, computadores, redes sociais ,aplicativo bancários e outro
 serviços que exigem senhas.  
 
1.2Como a computação pode contribuir?
A computação pode contribuir po meio do desenvolvimento por meio do desenvolvimento de um sistema que permita cadastrar ,organizar,consultar e proteger as senhas . Também pode oferecer recursos para gerar senhas fortes e ajudar os usuários a mantert suas informações organizadas e seguras 

Etapa 2 – Pensamento computacional
2.1Decomposição do problema.
o problem será dividido em quatro partes sendo elas:
1-cadastro de novas senhas 
2-armazenamento seguro de informações 
3-consulta e organização de senhas cadastradas 
4-geração de senhas fortes 

2.2Identificação de padrões.
Diferentes plataformas solicitam informações semelhantes,como nome de serviço, usuário, senha e data de cadastro. Essas informações podem seguir o mesmo padrão de organização 

2.3Abstração.
O sistema utilzará apenas as informações necessárias para o gerenciamento das senhas como nome da plataforma, nome de usuário e senha, sem armazenar dados desnecessários 

2.4Definição de uma estratégia de solução.
 Desenvolver um programa simples que permita cadastrar, consultar, e organizar senhas,  utilizando uma interface de fácil compreensão e mecanismo de proteção das informações 

Etapa 3 – Representação da solução
3.1 Pseudocódigo 

INÌCIO

Exibir menu principal 

1 - cadastrar senha
2 - consultar senhas 
3 - gerar senha 
4 - sair 

Ler opção do usuário 

Se opção = 1
    solicitar nome da plataforma 
    solicitar nome de usuário 
    solicitar senha 
    armazenar informação com segurança 

Se opção = 2
    solicitar autenticação 
    exibir senhas cadastradas 

Se opção = 3
    gerar uma senha forte 
    exibir resultado 

se opção = 4 
    enecerrar programa 

FIM 

3.2 Identificação das entradas, processamento e saídas.

Entrada: Nome da plataforma , 
         nome de usuário,
         senha e opção escolhida no menu

Processamento: Cadastro
               organização 
               proteção e consulta das informações 

Saída: confirmação de cadastro 
       exibição das informações autorizadas 
       geração de novas senhas 

    
3.3 Representação dos dados utilizados.

Informação          tipo de dado 
nome da plataforma - string
nome de usuário    - string
senha              - string
data de cadastro   - date ou int


Etapa 4 – Implementação ou prototipação
senhas = [ ]
while true:
    print("\n===== GERENCIADOR DE SENHAS =====")
    print("1 - cadastrar senha")
    print("2 - consultar senha")
    print("3 - sair")

    opção = input("Escolha uma -opção: ")

    if opção == "1":
        plataforma = input("nome da plataforma")
        usuario = input("nome de usuário")
        senha = input("digite a sneha")

        cadastro = {
            "plataforma": plataforma,
            "usuário": usuario,
            "senha": senha
        }

        senhas.append(cadastro)

        print("senha cadastrada com sucesso ")

    elif opção == "2":
        if len(senhas) == 0:
            print(" nenhuma senha cadastrada ")
        else:
            for cadastro in senhas:
                print("\nplataforma:", cadastro["plataforma"])
                print("usuário:", cadastro["usuario"])
                print("senha:," cadastro["senha"])

    elif opção == "3":
        print("programa encerrado")
        break

    else:
        print("opção inválida")


OBS: Esse é o mesmo cóidigo da pagina "resolução.py" apenas foi colado aqui para organização

Etapa 5 – Reflexão crítica:
Mateus vinicius : Na matéria de fundamentos da computação que foi ministra pelo professor Rondineli Seba foi possível aprendrer e praticar fundamentos essenciais da computação e do pensamneto lógico desde coisas mais básicas como conceitos de hardware e software um Heelo Word a coisas mais avançadas como esse projeto, também foi possível aprender como os computadores porcessam infomações e como os problemas podem ser divididos em etapas menores para facilitar a resolução a matéria de fundamnetos tmabém ensina a deixar o cotidiano mais leve com ajuda da computação 
