def conv_bin(end):
    end_formatado = 0
    j = 0

    for i in range(len(end) - 1, -1, -1):
        if end[i] == "1":
            end_formatado = end_formatado + 2 ** j
        j = j + 1
    
    return end_formatado

def bin2function(entrada):
    
    end_formatado = conv_bin(end)

    op = ""

    match x:
        case "0000":
            op = "Jns"
        case "0001":
            op = "Load"
        case "0010":
            op = "Store"
        case "0011":
            op = "Add"
        case "0100":
            op = "Sub"
        case "0101":
            op = "Input"
        case "0110":
            op = "Output"
        case "0111":
            op = "Halt"
        case "1000":
            op = "Skipcond"
        case "1001":
            op = "Jump"
        case "1010":
            op = "Clear"
        case "1011":
            op = "Addl"
        case "1100":
            op = "Jumpl"
        case "1101":
            op = "Loadl"
        case "1110":
            op = "Storel"
        case _:
            op = "invalido"

    return 

def printar(op, end):

    if op == "invalido":
        print("entrada invalida\n")
        return
    
    print(f"Instrucoes:\n\n{op}\n\nEnderecos acessados:\n\n{end}\n")
    return

def main():
    with open("entrada.txt", "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.readlines()
        linhas = len(conteudo)
        print(conteudo)
        print(linhas)

    for i in range(len(conteudo)):
        if conteudo[i] contain
        result = []
        bin2function(conteudo)
        x, end = map(str, conteudo.split())
    
    printar(op, end_formatado)
        
    return 0

main()