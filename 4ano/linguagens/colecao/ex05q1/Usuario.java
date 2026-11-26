package ex05q1;

public class Usuario {
    private String nome;
    private double peso;
    private double altura;

    public Usuario(String nome, double peso, double altura) {
        this.nome = nome;
        this.peso = peso;
        this.altura = altura;
    }

    public String getNome() {
        return nome;
    }

    public double calcularImc() {
        if (altura == 0) {
            throw new ArithmeticException("Altura não pode ser zero.");
        }
        return peso / (altura * altura);
    }
}