package ex04q2;

public class Main {
    public static void main(String[] args) {
        Colecionador colecionador = new Colecionador();

        LatinhaCerveja l1 = new LatinhaCerveja(1, "Skol", 350, "01/03/2025", "01/09/2025");
        LatinhaCerveja l2 = new LatinhaCerveja(2, "Brahma", 473, "10/04/2025", "10/10/2025");

        colecionador.associar("Redonda", l1);
        colecionador.associar("Vermelhona", l2);

        LatinhaCerveja encontrada = colecionador.buscar("Redonda");
        if (encontrada != null) {
            encontrada.imprimeDados();
        } else {
            System.out.println("Apelido não encontrado.");
        }
    }
}