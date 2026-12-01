def sumar(a, b):
    resultado = a + b
    return resultado


def suma(a, b):
    return a + b

def test_suma():
    assert suma(2, 3) == 5
    
x = 5
y = 3
z = sumar(x, y)
print(z)