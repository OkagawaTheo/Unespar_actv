package ex04q2;

public class LatinhaCerveja {
    private int id;
    private String marca;
    private int conteudo;
    private String fabricacao;
    private String validade;

    public LatinhaCerveja(int id, String marca, int conteudo, String fabricacao, String validade) {
        this.id = id;
        this.marca = marca;
        this.conteudo = conteudo;
        this.fabricacao = fabricacao;
        this.validade = validade;
    }

    public void imprimeDados() {
        System.out.println("ID: " + id);
        System.out.println("Marca: " + marca);
        System.out.println("Conteúdo: " + conteudo + " ml");
        System.out.println("Fabricação: " + fabricacao);
        System.out.println("Validade: " + validade);
    }
}