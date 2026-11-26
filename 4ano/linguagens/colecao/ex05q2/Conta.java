package ex05q2;

public class Conta {
    private double saldo;

    public Conta(double saldo) {
        this.saldo = saldo;
    }

    public double getSaldo() {
        return saldo;
    }

    public void saca(double valor) throws ContaExcecao {
        if (saldo < valor) {
            throw new ContaExcecao("Saldo insuficiente para saque de R$ " + valor);
        }
        saldo = saldo - valor;
    }
}