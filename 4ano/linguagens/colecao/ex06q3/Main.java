package ex06q3;

public class Main {
    public static void main(String[] args) {
        double[] numeros = {10.5, -32.5, -0.1, -0.9, 3.9, 3.1};

        for (int i = 0; i < numeros.length; i++) {
            double n = numeros[i];
            System.out.println("Número: " + n);
            System.out.println("Valor absoluto: " + Math.abs(n));
            System.out.println("Mais baixo: " + Math.floor(n));
            System.out.println("Mais alt): " + Math.ceil(n));
            System.out.println("Mais próximo: " + Math.rint(n));
            System.out.println("Arredondamento: " + Math.round(n));
            System.out.println();
        }
    }
}