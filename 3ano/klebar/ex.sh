

echo "Digite o nome do arquivo a ser criado: "
read nome_arquivo

touch $nome_arquivo

if [ -f "$nome_arquivo" ]; then
    echo "Arquivo $nome_arquivo criado com sucesso."
    echo "Localização: $(pwd)/$nome_arquivo"
    read -p "Digite algo para escrever no doc" conteudo
    echo "$conteudo" > "$nome_arquivo"
else echo "Erro ao criar o arquivo"
fi

