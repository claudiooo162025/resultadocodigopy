
def soma(A,B):
    C=A+B
    return C
def subtrair(D,E):
    F=D-E
    return F
def divisão(G,H):
    I=G/H
    return I
def multiplicação(J,K):
    L=J*K
    return L
def porcentagem(M,N):
    O=M*N/100
    return O
def potenciação(P,Q):
    R=P**Q
    return R
def fatorial(S):
    contador=S-1
    while contador>0:
        S=S*contador
        contador = contador-1
    return S
    
def raiz(T):
    U=T**0.5
    return U
    
loop = 0
while loop == 0:
    print("Digite 1 para soma")
    print("Digite 2 para subtrair")
    print("Digite 3 para divisão")
    print("Digite 4 para multiplicação")
    print("Digite 5 para porcentagem")
    print("Digite 6 para potenciação")
    print("Digite 7 para fatorial")
    print("Digite 8 para raiz")
    print("Digite 9 para converter real para dolar ")
    print("Digite 10 para converter cm para m")
    print("Digite 0 para sair\n")
   
    escolha = int(input())
    if escolha == 1:
        print("Digite um número pra somar:")
        A=int(input())
        B=int(input())
        C=A+B
        print("O resultado é:" + str(C) + "\n")
       
       
    if escolha == 2:
        print("\nDigite um número pra subtrair:")
        D=int(input())
        E=int(input())
        F=D-E
        print("\nO resultado é:" + str(F) + "\n")

    if escolha == 3:
        print("\nDigite um número pra dividir:")
        G=int(input())
        H=int(input())
        I=G/H
        print("O resultado é:" + str(I) + "\n")

    if escolha == 4:
        print("\nDigite um número pra multiplicar:")
        J=int(input())
        K=int(input())
        L=J*K
        print("O resultado é:" + str(L) + "\n")
       
    if escolha == 5:
        print("\nDigite um número e uma porcentagem:")
        M=int(input())
        N=int(input())
        O=M*N/100
        print("O resultado é:" + str(O) + "\n")
       
    if escolha == 6:
        print("\nDigite um número para potenciação:")
        P=int(input())
        Q=int(input())
        R=P**Q
        print("O resultado é:" + str(R) + "\n")
       
    if escolha == 7:
        print("\nDigite um número para fatoriar:")
        S=int(input())
        S=fatorial(S)
        print("O resultado é:" + str(S) + "\n")
        
    if escolha == 8:
        print("\nDigite um número para raiz:")
        T=int(input())
        U=raiz(T)
        print("O resultado é:" + str(U) + "\n")
        
    if escolha == 9:

        valor = float(input("Digite o valor em Dólares: U$ "))

        cotacao = float(input("Digite a cotação atual do Dólar em Reais: R$ "))

        convertido = valor * cotacao

        print(f"\nU$ {valor:.2f} equivale a R$ {convertido:.2f}")

    elif escolha == 10:
        converter_cm_para_metros()

    if escolha == 0:
        loop = 1
        
