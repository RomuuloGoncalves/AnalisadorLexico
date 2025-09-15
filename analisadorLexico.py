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
}

variaveis = ['varINT', 'varFLT', 'varSTR']

palavras_analisadas = {}
tokens = []

# Para verificar a abertura e fechamento de parenteses
verificar_parenteses = []

# Para verificar a abertura e fechamento de strings
dentro_string = False
verificar_strings = []

def definirIdToken(palavra, palavras_analisadas):
    # return palavra
    if palavra in palavras_analisadas:
        idToken = palavras_analisadas[palavra]
    else:
        idToken = len(palavras_analisadas)
        palavras_analisadas[palavra] = idToken
    return idToken

def verificarNumero(palavra):
    try:
        float(palavra)
        return True
    except (ValueError, TypeError):
        return False

with open ('./programa.txt', 'r') as linhas:
    for linha in linhas:
        palavras = linha.split()
        for palavra in palavras:

            if dentro_string and palavra != '"':
                verificar_strings.append(palavra)
                continue
    
            if palavra in simbolos:
                if palavra == '(':
                    verificar_parenteses.append(palavra)  # abriu, guarda
                elif palavra == ')':
                    if verificar_parenteses:  # existe algum '(' aberto?
                        verificar_parenteses.pop()  # fecha um parenteses
                    else:
                        tokens.append(['<ERRO NAO ENCONTRADO>', definirIdToken('', palavras_analisadas)])
                        continue

                tokens.append([f'<{simbolos[palavra]}>', definirIdToken(palavra, palavras_analisadas)])
            elif any(variavel in palavra for variavel in variaveis):
                tokens.append(['<identificador>', definirIdToken(palavra, palavras_analisadas)])
            elif verificarNumero(palavra):
                tokens.append(['<numero>', definirIdToken(palavra, palavras_analisadas)])
            elif palavra == '"':
                if dentro_string:
                    # fecha string e junta 
                    tokens.append(['<string>', " ".join(verificar_strings)])
                    verificar_strings = []
                    dentro_string = False
                else:
                    # abre string
                    dentro_string = True
                    verificar_strings = []
            else:
                tokens.append(['<ERRO NAO ENCONTRADO>', palavra])
        if verificar_parenteses:
            tokens.append(['<ERRO NAO ENCONTRADO>', ''])


print(tokens)