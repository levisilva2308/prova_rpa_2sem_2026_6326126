import sys

#execucao de comandos
def executar_comando(comando: str) -> int:
    try:
        import config

        config.validar_configuracoes()

        if comando == 'config':
            config.exibir_configuracoes()
            return 0

        else:
            print('comando invalido.')
            return 1
    
    except Exception as erro:
        print(f"Erro ao executar comando: {erro}")
        return 1

    #menu interativo
def menu() -> int:
        while True:
            print('\n=== RPA CONTAFACIL ===')
            print('1. Exibir configurações')
            print('2. Sair')

            opcao = input ('\nEscolha uma opção: ').strip()

            if opcao == '1':
                 executar_comando('config')

            elif opcao == '2':
                print('Encerrando o programa.')
                return 0
            else:
                print('Opção inválida. Tente novamente.')

#funcao principal
def main() -> int:
    try:
        if len(sys.argv) == 1:
            return menu()

        elif len(sys.argv) == 2:
            comando = sys.argv[1].strip().lower()
            return executar_comando(comando)

        else:
            print('Quantidade de argumentos inválida')
            return 1
    
    except KeyboardInterrupt:
        print('\nExecução interrompida pelo usuário.')
        return 1
    except Exception as erro:
        print(f'Erro inesperado: {erro}')
        return 1

    #ponto de entrada
if __name__ == '__main__':
    sys.exit(main())
