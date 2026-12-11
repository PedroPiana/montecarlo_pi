# Roda a versao serial e a paralela com varios numeros de processos,
# imprime uma tabela, salva resultados.csv e o grafico grafico.png.
# Uso: python benchmark.py

import os
import shutil
import subprocess
import sys
import time

import matplotlib.pyplot as plt

PONTOS = [100_000, 1_000_000, 10_000_000, 100_000_000]
PROCESSOS = [1, 2, 4, 6, 8, 12]

# mpiexec: no PATH (ambiente conda ativado) ou junto do Python (pacote impi-rt)
MPIEXEC = shutil.which("mpiexec") or os.path.join(
    os.path.dirname(sys.executable), "Library", "bin", "mpiexec.exe")


def rodar(comando):
    """Roda um comando e devolve (tempo do calculo, tempo total do comando)."""
    inicio = time.time()
    saida = subprocess.run(comando, capture_output=True, text=True).stdout
    total = time.time() - inicio
    calculo = float(saida.split("tempo = ")[1].split(" s")[0])
    return calculo, total


linhas = ["pontos,processos,tempo_calculo,tempo_total,speedup"]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))

for n in PONTOS:
    print(f"\nPontos: {n:,}")
    serial, serial_total = rodar([sys.executable, "serial.py", str(n)])
    print(f"  serial         calculo {serial:7.3f} s   total {serial_total:7.3f} s")
    linhas.append(f"{n},serial,{serial:.4f},{serial_total:.4f},1")

    speedups, totais = [], []
    for p in PROCESSOS:
        calc, total = rodar([MPIEXEC, "-n", str(p), sys.executable, "paralelo.py", str(n)])
        speedup = serial / calc
        print(f"  {p:2d} processos   calculo {calc:7.3f} s   total {total:7.3f} s   speedup {speedup:5.2f}")
        linhas.append(f"{n},{p},{calc:.4f},{total:.4f},{speedup:.2f}")
        speedups.append(speedup)
        totais.append(total)

    ax1.plot(PROCESSOS, speedups, "o-", label=f"{n:,} pontos")
    ax2.plot(PROCESSOS, totais, "o-", label=f"{n:,} pontos")
    ax2.axhline(serial_total, ls=":", color=ax2.lines[-1].get_color())

with open("resultados.csv", "w") as f:
    f.write("\n".join(linhas) + "\n")

ax1.plot(PROCESSOS, PROCESSOS, "k--", label="ideal")
ax1.set(title="Speedup (tempo do calculo)", xlabel="processos", ylabel="speedup")
ax2.set(title="Tempo total do comando (pontilhado = serial)", xlabel="processos",
        ylabel="tempo (s)", yscale="log")
for ax in (ax1, ax2):
    ax.set_xticks(PROCESSOS)
    ax.grid(alpha=0.3)
    ax.legend()
fig.tight_layout()
fig.savefig("grafico.png", dpi=120)
print("\nSalvo: resultados.csv e grafico.png")
