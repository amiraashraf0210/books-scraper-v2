# ...existing code...
import dis

def square(x):
    return x * x

def add(a, b):
    return a + b

dis.dis(square)
dis.dis(add)
