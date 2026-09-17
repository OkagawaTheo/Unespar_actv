package heranca3;

public class Vaca extends Mamifero {
    private boolean permiteOrdenha;

    public Vaca(String nome, int velocidade, boolean permiteOrdenha) {
        super(nome, velocidade);
        this.permiteOrdenha = permiteOrdenha;
    }

    public String ordenhar() {
        if (permiteOrdenha) {
            return "ordenhando";
        }
        return "";
    }

    public String falar() {
        return "Muuuu";
    }
}