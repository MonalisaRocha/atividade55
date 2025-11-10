# Peça ao usuário uma palavra e exiba-a invertida, sem usar [::-1].
# Dica: utilize um for percorrendo de trás para frente ou reversed().
palavra = input("Digite uma palavra: ")
palavra_inversa = "".join(reversed(palavra))
print(palavra_inversa)