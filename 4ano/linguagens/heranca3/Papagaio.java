package heranca3;

public class Papagaio extends Ave {
    private String vocabulario = "";

    public Papagaio(String nome) {
        super(nome);
    }

    public void setVocabulario(String vocabulario) {
        this.vocabulario = vocabulario;
    }

    public String falar() {
        return vocabulario;
    }
}