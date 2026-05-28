import os

def  encapsular_em_funcoes():
    # Define os locais dos arquivos
    pasta_origem = r"C:\Users\stephany62454976\Documents\exercicios"
    pasta_destino = r"C:\Users\stephany62454976\Documents\renomeados"
    
    # Cria a pasta de destino caso ela não exista
    os.makedirs(pasta_destino, exist_ok=True)
    
    # Laço passando pelas 100 questões de forma ordenada
    for i in range(1, 102):
        nome_arquivo = f'questao_{i}.py'
        caminho_origem = os.path.join(pasta_origem, nome_arquivo)
        caminho_destino = os.path.join(pasta_destino, nome_arquivo)
        
        if os.path.exists(caminho_origem):
            with open(caminho_origem, 'r', encoding = 'utf-8') as f_entrada:
                linhas = f_entrada.readlines()
            
            with open(caminho_destino, 'w', encoding = 'utf-8') as f_saida:
                f_saida.write(f'def q_{i}():\n')
                
                if linhas:
                    for texto in linhas:
                        f_saida.write(f"    {texto}")
                        
                else:
                    f_saida("    pass  #Arquivo vazio\n")
                    
            print(f'{nome_arquivo} encapsulado com sucesso na pasta {caminho_destino}')

    print('Processo 100% concluido!')

encapsular_em_funcoes()