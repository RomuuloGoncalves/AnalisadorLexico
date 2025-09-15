import re

simbolos = {
    # palavras reservadas
    'DEFINICOES': 'reservada',
    'INICIO': 'reservada',
    'LEIA': 'reservada',
    'IF': 'reservada',
    'ELSE': 'reservada',
    'PRINT': 'reservada',
    'FIM': 'reservada',

    # operdadores  matemáticos
    '+': 'matematico',
    '-': 'matematico',
    '/': 'matematico',
    '*': 'matematico',
    '^': 'matematico',
    '(': 'matematico',
    ')': 'matematico',

    # operadores
    ':=': 'operador',
    '==': 'operador',
    '<<': 'operador',
    '<=': 'operador',
    '>>': 'operador',
    '>=': 'operador',
    '&&': 'operador',
    '//': 'operador',
    ':': 'operador',
    ';': 'operador',
}

variaveis = ['varINT', 'varFLT', 'varSTR']

palavras_analisadas = {}
tokens = []

verificar_parenteses = []
dentro_string = False
verificar_strings = []

def definirIdToken(palavra, palavras_analisadas):
    if palavra in palavras_analisadas:
        idToken = palavras_analisadas[palavra]
    else:
        idToken = len(palavras_analisadas) + 1
        palavras_analisadas[palavra] = idToken
    return idToken

def verificarNumero(palavra):
    try:
        float(palavra)
        return True
    except (ValueError, TypeError):
        return False

with open ('./programa.txt', 'r') as linhas:
    for num_linha, linha in enumerate(linhas, 1):
        palavras = linha.split()

        for palavra in palavras:
            if palavra == '"':
                if dentro_string:
                    string_completa = " ".join(verificar_strings)
                    id_string = definirIdToken(string_completa, palavras_analisadas)
                    tokens.append(['<string>', id_string])
                    verificar_strings = []
                    dentro_string = False
                else:
                    dentro_string = True
                    verificar_strings = []
                continue

            if dentro_string:
                verificar_strings.append(palavra)
                continue

            if palavra in simbolos:
                if palavra == '(':
                    verificar_parenteses.append(palavra)
                elif palavra == ')':
                    if verificar_parenteses:
                        verificar_parenteses.pop()
                    else:
                        tokens.append(['<ERRO PARENTESE NAO ABERTO>', palavra])
                        continue
                tokens.append([f'<{simbolos[palavra]}>', definirIdToken(palavra, palavras_analisadas)])
            elif any(palavra.startswith(var) for var in variaveis):
                tokens.append(['<identificador>', definirIdToken(palavra, palavras_analisadas)])
            elif verificarNumero(palavra):
                tokens.append(['<numero>', definirIdToken(palavra, palavras_analisadas)])
            else:
                tokens.append(['<ERRO NAO ENCONTRADO>', palavra])

        if verificar_parenteses:
            tokens.append(['<ERRO PARENTESE NAO FECHADO>', f'na linha {num_linha}'])
            verificar_parenteses = []

        if dentro_string:
            tokens.append(['<ERRO STRING NAO FECHADA>', f'na linha {num_linha}'])
            dentro_string = False
            verificar_strings = []

print(tokens)

with open('gravacao_tokens.txt', 'w', encoding='utf-8') as f:
    f.write(str(tokens))

with open('tabela_simbolos.txt', 'w', encoding='utf-8') as f:
    tabela_invertida = {v: k for k, v in palavras_analisadas.items()}
    for id, simbolo in sorted(tabela_invertida.items()):
        f.write(f'{id}: {simbolo}\n')