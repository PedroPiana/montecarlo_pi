# Monte Carlo pi - versao SERIAL
# Uso: python serial.py 10000000

import random
import sys
import time

n = int(sys.argv[1])  # numero de pontos

inicio = time.time()

dentro = 0
for _ in range(n):
    x = random.random()
    y = random.random()
    if x * x + y * y <= 1:
        dentro += 1

pi = 4 * dentro / n
tempo = time.time() - inicio

print(f"pi = {pi:.6f}  tempo = {tempo:.3f} s")
