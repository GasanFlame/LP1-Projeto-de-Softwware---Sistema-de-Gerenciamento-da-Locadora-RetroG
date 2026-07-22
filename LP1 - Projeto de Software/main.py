"""Este programa simula o sistema de gerenciamento de uma locadora de jogos retrô chamada RetroG."""
"""Sua concepção e estrutura são totalmente voltadas para fins de estudo."""

import json


def cadastros_acessar(nome_arquivo="clientes_retrog.json"):
    """
    Lê um arquivo JSON contendo uma lista de dicionários de clientes e os exibe
    em ordem alfabética com um índice numérico crescente.
    """
    try:
        # Abre o arquivo JSON para leitura
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            clientes = json.load(arquivo)

        # Verifica se a lista de clientes está vazia
        if not clientes:
            print("Nenhum cliente cadastrado no sistema da RetroG no momento.")
            return

        # Ordena a lista de dicionários em ordem alfabética usando a chave 'nome'
        clientes_ordenados = sorted(clientes, key=lambda cliente: cliente['nome'].lower())

        print("\n=== LISTA DE CLIENTES (Ordem Alfabética) ===")

        # Exibe os clientes com um índice numérico crescente (começando do 1)
        for indice, cliente in enumerate(clientes_ordenados, start=1):
            nome = cliente.get('nome', 'Nome não informado')
            endereco = cliente.get('endereco', 'Endereço não informado')
            jogo_alugado = cliente.get('jogo_alugado', 'Nenhum jogo alugado no momento')

            print(f"[{indice}] Nome: {nome} | Endereço: {endereco} | Jogo Alugado: {jogo_alugado}")

        while True:
            opcao = int(input("Deseja editar ou excluir algum cadastro ([1] Sim / [2] Não)? "))
            if opcao == 1:
                cadastros_gerenciar()
            elif opcao == 2:
                cadastros_menu()
            else:
                print("Opção Inválida.")

    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' ainda não existe. Cadastre um cliente primeiro.")
    except json.JSONDecodeError:
        print(f"Erro: O arquivo '{nome_arquivo}' está vazio ou com o formato JSON corrompido.")
    except KeyError:
        print("Erro: Os dados no arquivo não contêm a chave 'nome' esperada para ordenação.")


def cadastros_criar(nome_arquivo="clientes_retrog.json"):
    """
    Função responsável por registrar (Create) um novo cliente na RetroG.
    Os dados são armazenados na memória em um dicionário e salvos no arquivo JSON.
    """
    # 1. Tenta carregar a lista de clientes existente para não sobrescrever os dados
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            clientes = json.load(arquivo)
    except FileNotFoundError:
        # Se o arquivo não existir (primeira execução), inicia uma lista vazia
        clientes = []
    except json.JSONDecodeError:
        print(f"Aviso: O arquivo '{nome_arquivo}' está vazio ou corrompido. Iniciando nova lista de clientes.")
        clientes = []

    print("\n=== CADASTRO DE NOVO CLIENTE ===")

    # 2. Coleta os dados do novo cliente
    nome = input("Digite o nome do cliente: ")
    endereco = input("Digite o endereço do cliente: ")
    jogo_alugado = input("Digite o nome do jogo alugado (deixe em branco se for apenas cadastro): ")

    # Tratamento simples caso o cliente não alugue nada no momento
    if not jogo_alugado.strip():
        jogo_alugado = "Nenhum jogo alugado no momento"

    # 3. Estruturas de Dados: Cria um dicionário para o novo cliente
    novo_cliente = {
        "nome": nome,
        "endereco": endereco,
        "jogo_alugado": jogo_alugado
    }

    # 4. Adiciona o dicionário à lista de clientes na memória do computador
    clientes.append(novo_cliente)

    # 5. Persistência de Dados: Salva a lista completa atualizada no arquivo JSON
    try:
        with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
            json.dump(clientes, arquivo, indent=4, ensure_ascii=False)
        print(f"\nSucesso! O cliente '{nome}' foi cadastrado.")
        cadastros_menu()
    except Exception as e:
        # Captura qualquer erro inesperado na hora de salvar
        print(f"Erro inesperado ao tentar salvar o arquivo: {e}")


def cadastros_gerenciar(nome_arquivo="clientes_retrog.json"):
    """
    Permite ao usuário digitar o índice de um cliente para editá-lo ou excluí-lo (apagar).
    Atualiza os dados na memória (Update/Delete) e salva de volta no arquivo JSON.
    """
    try:
        # 1. Ler (Read) os dados do arquivo JSON
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            clientes = json.load(arquivo)

        if not clientes:
            print("Nenhum cliente cadastrado no momento para edição ou exclusão.")
            return

        # Ordena a lista da mesma forma que a função de exibição para os índices baterem
        clientes_ordenados = sorted(clientes, key=lambda cliente: cliente['nome'].lower())

        # Solicita o índice numérico ao usuário
        indice = int(input("\nDigite o índice numérico do cliente que deseja editar ou excluir (ou '0' para cancelar): "))

        if indice == 0:
            print("Operação cancelada.")
            cadastros_menu()

        # Verifica se o índice é válido usando controle de fluxo if/else
        if 1 <= indice <= len(clientes_ordenados):
            # Encontra o dicionário do cliente na memória
            cliente_alvo = clientes_ordenados[indice - 1]

            print(f"\n=== Cadastro Selecionado: {cliente_alvo.get('nome')} ===")
            print("O que você deseja fazer com este cadastro?")
            print("[1] Editar")
            print("[2] Excluir")

            opcao = int(input("Escolha uma opção (1 ou 2): "))

            if opcao == 1:
                # 2. Atualizar (Update) os dados na estrutura de dados em memória
                print(f"\n=== Editando o cadastro de: {cliente_alvo.get('nome')} ===")
                print("Dica: Deixe em branco e aperte Enter para manter a informação atual.")

                novo_nome = input(f"Novo nome (atual: {cliente_alvo.get('nome')}): ")
                novo_endereco = input(f"Novo endereço (atual: {cliente_alvo.get('endereco')}): ")
                novo_jogo = input(f"Novo jogo alugado (atual: {cliente_alvo.get('jogo_alugado')}): ")

                if novo_nome.strip():
                    cliente_alvo['nome'] = novo_nome
                if novo_endereco.strip():
                    cliente_alvo['endereco'] = novo_endereco
                if novo_jogo.strip():
                    cliente_alvo['jogo_alugado'] = novo_jogo

                print(f"\nSucesso! O cadastro de '{cliente_alvo['nome']}' foi atualizado.")

            elif opcao == 2:
                # 3. Deletar (Delete): Remove o cliente da lista na memória
                nome_excluido = cliente_alvo.get('nome')
                clientes_ordenados.pop(indice - 1)
                print(f"\nSucesso! O cadastro de '{nome_excluido}' foi apagado permanentemente do sistema.")

            else:
                print("Opção inválida. Operação cancelada.")
                cadastros_menu()

            # 4. Persistência de Dados: Salva as alterações de volta no arquivo JSON
            with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
                json.dump(clientes_ordenados, arquivo, indent=4, ensure_ascii=False)

        else:
            print("Erro: O índice digitado está fora dos limites. Digite um número válido da lista.")
            cadastros_gerenciar()

    except ValueError:
        # Tratamento de Exceções (Diferencial)
        print("Erro: Entrada inválida. Por favor, digite apenas números inteiros para o índice.")
    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado. Cadastre um cliente primeiro.")
    except json.JSONDecodeError:
        print(f"Erro: O arquivo '{nome_arquivo}' está corrompido ou vazio.")


def cadastros_menu():
    """
    Abre o menu de cadastros do sistema.
    """
    print("=== ÁREA DE CADASTROS ===\n""")
    print("1- ACESSAR: acessar, editar ou excluir cadastros.")
    print("2- CRIAR: cadastrar um novo cliente.")
    print("3- VOLTAR: retornar ao menu anterior.\n""")
    menu_func = int(input("Escolha um comando (1, 2 ou 3): "))

    if menu_func == 1:
        cadastros_acessar()
    elif menu_func == 2:
        cadastros_criar()
    elif menu_func == 3:
        menu_inicial()


def catalogo_acessar(nome_arquivo="jogos_retrog.json"):
    """
    Lê um arquivo JSON contendo uma lista de dicionários de jogos e os exibe
    em ordem alfabética com um índice numérico crescente.
    """
    try:
        # Abre o arquivo JSON para leitura
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            jogos = json.load(arquivo)

        # Verifica se a lista de jogos está vazia
        if not jogos:
            print("Nenhum jogo cadastrado no sistema da RetroG no momento.")
            return

        # Ordena a lista de dicionários em ordem alfabética usando a chave 'nome'
        jogos_ordenados = sorted(jogos, key=lambda jogo: jogo['nome'].lower())

        print("\n=== LISTA DE JOGOS (Ordem Alfabética) ===")

        # Exibe os jogos com um índice numérico crescente (começando do 1)
        for indice, jogo in enumerate(jogos_ordenados, start=1):
            nome = jogo.get('nome', 'Nome não informado')
            genero = jogo.get('genero', 'Gênero não informado')
            status = jogo.get('status', 'Nenhuma')

            print(f"[{indice}] Nome: {nome} | Gênero: {genero} | Disponibilidade: {status}")

        while True:
            opcao = int(input("Deseja editar ou excluir algum jogo ([1] Sim / [2] Não)? "))
            if opcao == 1:
                catalogo_gerenciar()
            elif opcao == 2:
                catalogo_menu()
            else:
                print("Opção Inválida.")

    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' ainda não existe. Cadastre um jogo primeiro.")
    except json.JSONDecodeError:
        print(f"Erro: O arquivo '{nome_arquivo}' está vazio ou com o formato JSON corrompido.")
    except KeyError:
        print("Erro: Os dados no arquivo não contêm a chave 'nome' esperada para ordenação.")


def catalogo_criar(nome_arquivo="jogos_retrog.json"):
    """
    Função responsável por registrar (Create) um novo jogo na RetroG.
    Os dados são armazenados na memória em um dicionário e salvos no arquivo JSON.
    """
    # 1. Tenta carregar a lista de jogos existente para não sobrescrever os dados
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            jogos = json.load(arquivo)
    except FileNotFoundError:
        # Se o arquivo não existir (primeira execução), inicia uma lista vazia
        jogos = []
    except json.JSONDecodeError:
        print(f"Aviso: O arquivo '{nome_arquivo}' está vazio ou corrompido. Iniciando nova lista de jogos.")
        jogos = []

    print("\n=== CADASTRO DE NOVO JOGO ===")

    # 2. Coleta os dados do novo jogo
    nome = input("Digite o nome do jogo: ")
    genero = input("Digite o gênero do jogo: ")
    status = input("Digite o status de disponibilidade do jogo (deixe em branco se for apenas cadastro): ")

    # 3. Estruturas de Dados: Cria um dicionário para o novo jogo
    novo_jogo = {
        "nome": nome,
        "genero": genero,
        "status": status
    }

    # 4. Adiciona o dicionário à lista de jogos na memória do computador
    jogos.append(novo_jogo)

    # 5. Persistência de Dados: Salva a lista completa atualizada no arquivo JSON
    try:
        with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
            json.dump(jogos, arquivo, indent=4, ensure_ascii=False)
        print(f"\nSucesso! O jogo '{nome}' foi cadastrado.")
        cadastros_menu()
    except Exception as e:
        # Captura qualquer erro inesperado na hora de salvar
        print(f"Erro inesperado ao tentar salvar o arquivo: {e}")


def catalogo_gerenciar(nome_arquivo="jogos_retrog.json"):
    """
    Permite ao usuário digitar o índice de um jogo para editá-lo ou excluí-lo (apagar).
    Atualiza os dados na memória (Update/Delete) e salva de volta no arquivo JSON.
    """
    try:
        # 1. Ler (Read) os dados do arquivo JSON
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            jogos = json.load(arquivo)

        if not jogos:
            print("Nenhum jogo cadastrado no momento para edição ou exclusão.")
            return

        # Ordena a lista da mesma forma que a função de exibição para os índices baterem
        jogos_ordenados = sorted(jogos, key=lambda jogo: jogo['nome'].lower())

        # Solicita o índice numérico ao usuário
        indice = int(input("\nDigite o índice numérico do jogo que deseja editar ou excluir (ou '0' para cancelar): "))

        if indice == 0:
            print("Operação cancelada.")
            catalogo_menu()

        # Verifica se o índice é válido usando controle de fluxo if/else
        if 1 <= indice <= len(jogos_ordenados):
            # Encontra o dicionário do jogo na memória
            jogo_alvo = jogos_ordenados[indice - 1]

            print(f"\n=== Jogo Selecionado: {jogo_alvo.get('nome')} ===")
            print("O que você deseja fazer com este jogo?")
            print("[1] Editar")
            print("[2] Excluir")

            opcao = int(input("Escolha uma opção (1 ou 2): "))

            if opcao == 1:
                # 2. Atualizar (Update) os dados na estrutura de dados em memória
                print(f"\n=== Editando o cadastro de: {jogo_alvo.get('nome')} ===")
                print("Dica: Deixe em branco e aperte Enter para manter a informação atual.")

                novo_nome = input(f"Novo nome (atual: {jogo_alvo.get('nome')}): ")
                novo_genero = input(f"Novo endereço (atual: {jogo_alvo.get('endereco')}): ")
                novo_status = input(f"Novo jogo alugado (atual: {jogo_alvo.get('jogo_alugado')}): ")

                if novo_nome.strip():
                    jogo_alvo['nome'] = novo_nome
                if novo_genero.strip():
                    jogo_alvo['endereco'] = novo_genero
                if novo_status.strip():
                    jogo_alvo['jogo_alugado'] = novo_status

                print(f"\nSucesso! O registro do jogo '{jogo_alvo['nome']}' foi atualizado.")

            elif opcao == 2:
                # 3. Deletar (Delete): Remove o jogo da lista na memória
                nome_excluido = jogo_alvo.get('nome')
                jogos_ordenados.pop(indice - 1)
                print(f"\nSucesso! O registro do jogo '{nome_excluido}' foi apagado permanentemente do sistema.")

            else:
                print("Opção inválida. Operação cancelada.")
                catalogo_menu()

            # 4. Persistência de Dados: Salva as alterações de volta no arquivo JSON
            with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
                json.dump(jogos_ordenados, arquivo, indent=4, ensure_ascii=False)

        else:
            print("Erro: O índice digitado está fora dos limites. Digite um número válido da lista.")
            catalogo_gerenciar()

    except ValueError:
        # Tratamento de Exceções (Diferencial)
        print("Erro: Entrada inválida. Por favor, digite apenas números inteiros para o índice.")
    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado. Cadastre um jogo primeiro.")
    except json.JSONDecodeError:
        print(f"Erro: O arquivo '{nome_arquivo}' está corrompido ou vazio.")


def catalogo_menu():
    """
    Abre o menu de catálogo do sistema.
    """
    print("=== ÁREA DO CATÁLOGO ===\n""")
    print("1- ACESSAR: acessar, editar ou excluir umm jogo do catálogo.")
    print("2- CRIAR: registrar um jogo novo no estoque.")
    print("3- VOLTAR: retornar ao menu anterior.\n""")
    menu_func = int(input("Escolha um comando (1, 2 ou 3): "))

    if menu_func == 1:
        catalogo_acessar()
    elif menu_func == 2:
        catalogo_criar()
    elif menu_func == 3:
        menu_inicial()


def menu_inicial():
    """
    Opções iniciais do programa.
    """
    print("=== RETROG ===\n""")
    print("Bem vindo ao sistema de gerenciamento da locadora RetroG.\n""")
    print("1- CADASTROS: acessar, criar ou editar cadastros.")
    print("2- CATÁLOGO: acessar ao estoque de jogos retrô da locadora.")
    print("3- SAIR: fechar programa.\n""")
    menu = int(input("Escolha um comando (1, 2 ou 3): "))

    if menu == 1:
        cadastros_menu()
    elif menu == 2:
        catalogo_menu()
    elif menu == 3:
        print("Encerrando o programa... Até mais.")
        return
    else:
        print("Opção Inválida")


menu_inicial()
