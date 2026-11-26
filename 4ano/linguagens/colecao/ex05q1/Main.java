package ex05q1;

import java.util.ArrayList;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        ArrayList<Usuario> usuarios = new ArrayList<>();
        String continuar = "s";

        while (continuar.equalsIgnoreCase("s")) {
            System.out.print("Nome completo: ");
            String nome = sc.nextLine();

            try {
                System.out.print("Peso (kg): ");
                double peso = Double.parseDouble(sc.nextLine());
                System.out.print("Altura (m): ");
                double altura = Double.parseDouble(sc.nextLine());

                if (peso < 0 || altura < 0) {
                    throw new NumberFormatException();
                }

                usuarios.add(new Usuario(nome, peso, altura));
            } catch (NumberFormatException e) {
                System.out.println("Entrada inválida para peso ou altura. Usuário não cadastrado.");
            }

            System.out.print("Cadastrar outro usuário? (s/n): ");
            continuar = sc.nextLine();
        }

        for (Usuario u : usuarios) {
            try {
                double imc = u.calcularImc();
                System.out.printf("%s - IMC: %.2f%n", u.getNome(), imc);
            } catch (ArithmeticException e) {
                System.out.println(u.getNome() + " - Erro: " + e.getMessage());
            }
        }

        sc.close();
    }
}