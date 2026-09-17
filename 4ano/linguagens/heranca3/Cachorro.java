package heranca3;

public class Cachorro extends Mamifero {
    private boolean tipoLatido;

    public Cachorro(String nome, int velocidade) {
        super(nome, velocidade);
    }

    public void setLateAlto() {
        this.tipoLatido = true;
    }

    public void setLateBaixo() {
        this.tipoLatido = false;
    }

    public String falar() {
        if (tipoLatido) {
            return "AU, AU";
        }
        return "au, au";
    }
}