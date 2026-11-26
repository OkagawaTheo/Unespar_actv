#!/bin/bash

echo "=== RELATÓRIO ==="
echo "Data: $(date)"
echo "Usuario: $USER"
echo "Hostname: $(hostname)"

echo "---"

echo "Exercicio 1"
n=1
while [ $n -le 10 ]; do
    result=$((5 * n))
    echo "5 x $n = $result"
    n=$((n + 1))
done

echo "---"

echo "Exercicio 2"
n=10
while [ $n -ge 0 ]; do
    echo $n
    n=$((n - 1))
done

echo "---"

echo "Exercicio 3"
PS3="Escolha um numero ou 4 p/sair: "
select fruta in banana laranja abacate sair; do
    if [[ $fruta == "sair" ]]; then
        break
    fi
    echo "Você escolheu $fruta"
    break
done