import importlib # serve para chamar a biblioteca sem precisar copiar o codigo inteiro.

while True:
    n = input("\nQual questão testar? (0 para sair): ")
    if n == '0': # forma para encerrar o programa
        break
    
    try:# uma proteção para ajudar o codigo a não quebrar
       
        modulo = importlib.import_module(f"questao_{n}()") # serve para abrir a questão escolhida.
        getattr(modulo, f"q_{n}")() # serve para encontrar e execultar a questão.
    except Exception:# mostar a uma mensagem caso aconteça algum erro
        print('erro!!')
        
        #explique o erro