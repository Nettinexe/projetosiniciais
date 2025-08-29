chave = input("Digite a base da sua senha: (Chave)")
senha = ""

for letra in chave:
    if letra in "Aa":senha = senha + "b"
    elif letra in "Bb":senha = senha + "c"
    elif letra in "Cc":senha = senha + "d"
    elif letra in "Dd":senha = senha + "e"
    elif letra in "Ee":senha = senha + "3"
    elif letra in "Ff":senha = senha + "g"
    elif letra in "Oo": senha =senha + "0"
    elif letra in "Ss": senha = senha + "5"
    elif letra in "Ii": senha = senha + "1"
    else: senha = senha + letra
print("Esta é sua nova senha:",senha)
            