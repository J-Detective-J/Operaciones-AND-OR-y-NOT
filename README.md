# Operaciones-AND-OR-y-NOT
2 programas que hacen suma o resta en binarios utilizando compuertas logicas

## Ejecutar codigo
*Es necesario python 3 o mayor <br>
1. Abre la terminal
2. Ubicate en la carpeta "operaciones"
3. Ejecuta el codigo<br>`python` seguido de `suma.py` o `resta.py`

Diria que la resta suele tener fallos a la hora de mostrar el negativo en binario, puede ser corregido.

# Funcionamiento
En primer lugar despues de recibir los datos, realiza la transformacion de decimal a binario utilizando el siguiente codigo <br>
```def decimal_a_binario4(n):```<br>
&emsp;```return [(n >> i) & 1 for i in range(4)]```<br>
Toma un número decimal n y devuelve una lista con exactamente 4 bits.<br>

El XOR no pude imaginarme como pudo ser, asi que viendo la documentacion se explico que era: <br> `A⊕B=(A OR B) AND NOT(A AND B) `<br>
<br> El Sumador funciona asi:<br>`(a XOR b) XOR cin`<br>
El `cin` se utiliza para almacenar el "exceso"; El `carry` se utiliza para la suma siguiente del bit.
<br>
Para la resta se utiliza esta "forma" de compuerta logica
`A−B=A+(NOT(B)+1)`


