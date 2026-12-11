# Monte Carlo pi - versao PARALELA com MPI
# Uso: mpiexec -n 4 python paralelo.py 10000000

import random
import sys

from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()  # numero deste processo 
size = comm.Get_size()  # total de processos

n = int(sys.argv[1])  # numero total de pontos

# Cada processo calcula uma parte dos pontos
n_local = n // size

# Semente diferente em cada processo; 
random.seed(rank)

comm.Barrier()  # todos comecam juntos
inicio = MPI.Wtime()

dentro_local = 0
for _ in range(n_local):
    x = random.random()
    y = random.random()
    if x * x + y * y <= 1:
        dentro_local += 1

# Soma as contagens de todos os processos no processo 0
dentro_total = comm.reduce(dentro_local, op=MPI.SUM, root=0)

tempo = MPI.Wtime() - inicio

if rank == 0:
    pi = 4 * dentro_total / (n_local * size)
    print(f"pi = {pi:.6f}  tempo = {tempo:.3f} s  processos = {size}")
