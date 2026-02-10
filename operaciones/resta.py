# Operaciones
def AND(a, b):
    return a & b

def OR(a, b):
    return a | b

def NOT(a):
    return 1 - a


# XOR
def XOR(a, b):
    return AND(OR(a, b), NOT(AND(a, b)))


# Sumador bit
def altasuma(a, b, cin):
    suma = XOR(XOR(a, b), cin)
    carry = OR(AND(a, b), AND(cin, XOR(a, b)))
    return suma, carry


# decimal a binario 
def decimal_a_binario(n):
    return [(n >> i) & 1 for i in range(4)]


# Restador
def restador(a_dec, b_dec):
    A = decimal_a_binario(a_dec)
    B = decimal_a_binario(b_dec)

    # Complemento del dato b
    B_not = [NOT(bit) for bit in B]

    resultado = []
    carry = 1   # +1 del complemento

    for i in range(4):
        s, carry = altasuma(A[i], B_not[i], carry)
        resultado.append(s)

    return A, B, resultado, carry


# troste 2
a = int(input("Primer numero (0-15): "))
b = int(input("Segundo numero (0-15): "))

A, B, R, carry = restador(a, b)

print("\nResultado:")
print("A =", A[::-1])
print("B =", B[::-1])
print("R =", R[::-1])

print("Resultado decimal:", a - b)
