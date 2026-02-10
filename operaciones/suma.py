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


# Sumador entero
def sumador_bits(a_dec, b_dec):
    A = decimal_a_binario(a_dec)
    B = decimal_a_binario(b_dec)

    resultado = []
    carry = 0

    for i in range(4):
        s, carry = altasuma(A[i], B[i], carry)
        resultado.append(s)

    return A, B, resultado, carry


# troste
a = int(input("Ingrese el primer número (0-15): "))
b = int(input("Ingrese el segundo número (0-15): "))

A, B, R, carry = sumador_bits(a, b)

print("\nResultado:")
print("A =", A[::-1])
print("B =", B[::-1])
print("Resultado=", R[::-1])

print("decimal:", a + b)
