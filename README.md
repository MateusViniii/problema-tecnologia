# P3-Fundamentos da computação-tecnologia- Gerenciador de senhas
Trabalho para obtenção de nota P3 na matéria de fundamentos da computação!
Problema: gerenciamneto de senha 

Nome dos estudantes: Mateus Vinicius Santos Farias, Ruan Lucas Lopes do Nascimento, Werick Gabriel Marinho Veras, Marcus Vinicius Mesquita Pereira Rocha.

Instituição: Universidade Federal Do Maranhão - UFMA.
Descrição do problema: Dificuldade no gerencimaneto de senhas como por exemplo de bancos,contas de sites, etc..

Fundamentos utilizados: Variáveis, dados, estrutura condicionais, estrutura de repetição, lista, dicionário, entrada e saída de dados, operadroes lógicos.

Solução: Criação de um sistema que administra e organiza as senhas. 

Etapa 1 – Compreensão do problema
Gerenciamento de senhas: O problema identificado é a dificuldade de criar, 
armazenar e organizar senhas de diferentes contas e plataformas. 

1.1 - Quem será beneficiado?
Pessoas que utilizam aparelhos celular, computadores, redes sociais, aplicativos bancários e outros serviços que exigem senhas.  
 
1.2 - Como a computação pode contribuir?
A computação pode contribuir por meio do desenvolvimento de um sistema que permita cadastrar, organizar, consultar e proteger as senhas. Também pode oferecer recursos para gerar senhas fortes e ajudar os usuários a manter suas informações organizadas e seguras. 

Etapa 2 – Pensamento computacional
2.1 - Decomposição do problema.
o problema será dividido em quatro partes, sendo elas:
1-cadastro de novas senhas; 
2-armazenamento seguro de informações; 
3-consulta e organização de senhas cadastradas;
4-geração de senhas fortes;

2.2 - Identificação de padrões.
Diferentes plataformas solicitam informações semelhantes, como nome de serviço, usuário, senha e data de cadastro. Essas informações podem seguir o mesmo padrão de organização. 

2.3 - Abstração.
O sistema utilizará apenas as informações necessárias para o gerenciamento das senhas como nome da plataforma, nome de usuário e senha, sem armazenar dados desnecessários. 

2.4 - Definição de uma estratégia de solução.
Desenvolver um programa simples que permita cadastrar, consultar e organizar senhas, utilizando uma interface de fácil compreensão e mecanismo de proteção das informações. 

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
Mateus Vinicius: Na matéria de fundamentos da computação que foi ministrada pelo professor Rondineli Seba foi possível aprendrer e praticar fundamentos essenciais da computação e do pensamento lógico desde coisas mais básicas como conceitos de hardware e software um Hello World a coisas mais avançadas como esse projeto, também foi possível aprender como os computadores porcessam infomações e como os problemas podem ser divididos em etapas menores para facilitar a resolução, a matéria de fundamnetos também ensina a deixar o cotidiano mais leve com ajuda da computação;

Marcus Vinicius: Na disciplina de Fundamentos da Computação, aprendi na prática como transformar problemas reais em algoritmos estruturados usando Python. Trabalhei com lógica de programação, estruturas de repetição (while e for), condicionais (if/elif/else e match/case) e manipulação de dados com listas e dicionarios. Além da sintaxe, a matéria me ensinou a organizar o raciocínio computacional e construir soluções funcionais passo a passo. Foi uma base essencial para entender como estruturar códigos limpos e resolver problemas de forma lógica.

Ruan Lucas: Com essa disciplina, aprendi a usar o pensamento computacional para quebrar um problema em partes menores e organizar a lógica antes de sair escrevendo código. Na prática, comecei a lidar com tipos de dados como str para textos, int para números inteiros e float para valores decimais, exibindo resultados na tela com print. Com if, elif e else, aprendi a tomar decisões conforme as condições do programa, com while e for, a repetir tarefas com controle, e com listas e dicionários, a guardar e estruturar informações de um jeito mais organizado e útil.

Werick Gabriel: A disciplina de fundamentos da computação me ensinou e relembrou sobre a história da computação, sua importância, e a lógica de funcionamento de um computador, desde o CPU, memória principal e secundária, CACHE, e I/O. Ao mesmo tempo reviveu o básico da linguagem de programação no Python, e as maneiras de organizar e lidar com variáveis. Tudo isso unificou de forma muito boa a parte de funcionamento do Hardware, pensamento computacional, e como traduzir esse pensamento através da linguagem de programação. Foi uma disciplina que de fato auxiliou a construir uma base de como devemos organizar nosso pensamento e lógica quando se trata de computadores e suas linguagens.
