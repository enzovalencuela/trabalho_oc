# ============================================================================================= #
# FUNÇÃO QUE VALIDA AS ENTRADAS
def entradas_validas(op, end):
    # VERIFICA SE O TAMANHO DA INSTRUÇÃO E ENDEREÇO ESTÃO CORRETOS
    if len(op) != 4 or len(end) != 12:
            print("Entrada invalida\n")
            return False
    
    # VERIFICA SE OS CARACTERES DA INSTRUÇÃO SÃO VÁLIDOS
    for x in op:
        if x not in "01":
            print("Entrada invalida\n")
            return False
    
    # VERIFICA SE OS CARACTERES DO ENDEREÇO SÃO VÁLIDOS
    for y in end:
        if y not in "01":
            print("Entrada invalida\n")
            return False
    
    return True

# ============================================================================================= #
# FUNÇÃO QUE CONVERTE O ENDEREÇO BINÁRIO PARA DECIMAL
def converter_endereco(end):
    end_formatado = 0
    j = 0

    # PERCORRE O ENDEREÇO DE TRÁS PARA FRENTE, CONVERTENDO CADA BIT PARA DECIMAL E SOMANDO AO RESULTADO FINAL
    for i in range(len(end) - 1, -1, -1):
        if end[i] == "1":
            end_formatado += 2 ** j
        j = j + 1
    
    return end_formatado

# ============================================================================================= #
# FUNÇÃO QUE CONVERTE A INSTRUÇÃO BINÁRIA PARA SEU NOME CORRESPONDENTE
def converter_operacao(op):
    op_formatado = ""

    # UTILIZA UM MATCH CASE PARA CONVERTER A INSTRUÇÃO BINÁRIA PARA SEU NOME CORRESPONDENTE
    match op:
        case "0000":
            op_formatado = "Jns"
        case "0001":
            op_formatado = "Load"
        case "0010":
            op_formatado = "Store"
        case "0011":
            op_formatado = "Add"
        case "0100":
            op_formatado = "Sub"
        case "0101":
            op_formatado = "Input"
        case "0110":
            op_formatado = "Output"
        case "0111":
            op_formatado = "Halt"
        case "1000":
            op_formatado = "Skipcond"
        case "1001":
            op_formatado = "Jump"
        case "1010":
            op_formatado = "Clear"
        case "1011":
            op_formatado = "Addl"
        case "1100":
            op_formatado = "Jumpl"
        case "1101":
            op_formatado = "Loadl"
        case "1110":
            op_formatado = "Storel"

    return op_formatado

# ============================================================================================= #
# FUNÇÃO QUE IMPRIME NO ARQUIVO DE SAÍDA AS INSTRUÇÕES E OS ENDEREÇOS CONVERTIDOS
def printar(saidas):
    # ABRE O ARQUIVO DE SAÍDA E ESCREVE AS INSTRUÇÕES E ENDEREÇOS CONVERTIDOS
    with open("saida.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(f"Instrucoes:\n")
        
        # PERCORRE A LISTA DE CONVERTIDA E ESCREVE AS INSTRUÇÕES NO ARQUIVO DE SAÍDA
        for i in range(len(saidas)):
            op = saidas[i].split()[0]
            arquivo.write(f"{op}\n")
        
        arquivo.write(f"\nEnderecos acessados:\n")
        # PERCORRE A LISTA DE CONVERTIDA E ESCREVE OS ENDEREÇOS NO ARQUIVO DE SAÍDA
        for j in range(len(saidas)):
            end = saidas[j].split()[1]
            arquivo.write(f"{end}\n")
    
    print("Saida gerada com sucesso!\n")
    
    return

# ============================================================================================= #
# FUNÇÃO PRINCIPAL QUE LÊ O ARQUIVO DE ENTRADA, CHAMA AS FUNÇÕES DE VALIDAÇÃO, CONVERSÃO E IMPRESSÃO
def main():

    
    # ABRE O ARQUIVO DE ENTRADA COM CODIFICADO EM UTF-8
    with open("entrada.txt", "r", encoding="utf-8") as arquivo:
        # TODAS AS LINHAS DO ARQUIVO DE ENTRADA SÃO ARMAZENADOS NA VARIAVEL CONTEUDO
        conteudo = arquivo.readlines()
    
    saidas = []

    # PERCORRE O CONTEÚDO DO ARQUIVO DE ENTRADA
    for i in range(len(conteudo)):
        op, end = map(str, conteudo[i].split())
        
        # INSTÂNCIA A FUNÇÃO DE VALIDAÇÃO DAS ENTRADAS, SE ALGUMA ENTRADA FOR INVÁLIDA, O PROGRAMA É ENCERRADO
        if(entradas_validas(op, end) == False):
            return 1
      
        # INSTÂNCIA AS FUNÇÕES DE CONVERSÃO DAS INSTRUÇÕES E ENDEREÇOS
        end_formatado = converter_endereco(end)
        op_formatado = converter_operacao(op)
        
        # ADICIONA A INSTRUÇÃO E O ENDEREÇO CONVERTIDOS À LISTA DE SAÍDA
        saidas.append(f"{op_formatado} {end_formatado}")
    
    # INSTÂNCIA A FUNÇÃO DE IMPRESSÃO DAS INSTRUÇÕES E ENDEREÇOS CONVERTIDOS, NO ARQUIVO DE SAÍDA
    printar(saidas)
    
    return 0

main()
