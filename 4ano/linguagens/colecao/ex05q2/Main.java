package ex05q2;

public class Main {
    public static void main(String[] args) {
        Conta conta = new Conta(500);

        try {
            conta.saca(200);
            System.out.println("Saque realizado. Saldo: " + conta.getSaldo());
            conta.saca(400);
            System.out.println("Saque realizado. Saldo: " + conta.getSaldo());
        } catch (ContaExcecao e) {
            System.out.println("Erro: " + e.getMessage());
        }
    }
}