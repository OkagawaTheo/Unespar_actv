echo "=== RELATÓRIO ==="
echo "Data: $(date)"
echo "Usuário: $USER"
echo "Hostname: $(hostname)"
echo  $(uptime -p)

SENHA_CORRETA="1234"
entrada=""

until [ "$entrada" = "$SENHA_CORRETA" ]; do
    read -s -p "Digite a senha: " entrada
    echo
    if [ "$entrada" != "$SENHA_CORRETA" ]; then
        echo "Senha incorreta, tente novamente."
    fi
done
echo "Senha correta! Vamos para o palpite." 




NUMERO_FIXO=7  
palpite=0

until [ "$palpite" -eq "$NUMERO_FIXO" ]; do
    read -p "Digite seu palpite (1 a 10): " palpite
    if [ "$palpite" -ne "$NUMERO_FIXO" ]; then
        echo "Errado, tente novamente."
    fi
done
echo "Parabéns, você acertou o número $NUMERO_FIXO!" 




nomes=("Ana" "Bruno" "Carla")

echo "Nomes individuais:"
echo "${nomes[0]}"
echo "${nomes[1]}"
echo "${nomes[2]}"





times=("Corinthians" "Flamengo" "Palmeiras")

echo "Times individuais:"
echo "${times[0]}"
echo "${times[1]}"
echo "${times[2]}"


valores=(10 20 30 40 50)

echo "Exibindo a partir do quarto valor:"
echo "${valores[3]}"  
echo "${valores[4]}"