#!/usr/bin/env python3
import random

def sortear(nomes, grupos=1):
    embaralhado = nomes[:]
    random.shuffle(embaralhado)
    if grupos == 1:
        return [embaralhado]
    size = len(nomes)//grupos
    return [embaralhado[i*size:(i+1)*size] for i in range(grupos)]

def main():
    print("=== Sorteador de Nomes ===")
    entrada = input("\nNomes (separados por vírgula): ")
    nomes = [n.strip() for n in entrada.split(",") if n.strip()]
    if not nomes:
        print("Nenhum nome fornecido"); return
    modo = input("Sortear [1] ordem aleatória  [2] dividir em grupos: ")
    if modo == "2":
        try:
            g = int(input(f"Quantos grupos? (máx {len(nomes)}): "))
        except ValueError: g = 1
        g = max(1, min(g, len(nomes)))
    else:
        g = 1
    resultado = sortear(nomes, g)
    print()
    if g == 1:
        print("Ordem sorteada:")
        for i, n in enumerate(resultado[0], 1):
            print(f"  {i:2}. {n}")
    else:
        for i, grupo in enumerate(resultado, 1):
            print(f"  Grupo {i}: {', '.join(grupo)}")

if __name__ == "__main__":
    while True:
        main()
        if input("\nSortear novamente? (s/n): ").lower() != "s": break
