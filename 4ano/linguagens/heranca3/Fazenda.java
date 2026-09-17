package heranca3;

public class Fazenda {
    public static void main(String[] args) {
        BemTeVi btv = new BemTeVi("Bento");
        Papagaio papagaio = new Papagaio("Loro");
        Cachorro cao = new Cachorro("Rex", 3);
        Vaca vaca = new Vaca("Mimosa", 1, true);

        papagaio.setVocabulario("Ola");
        cao.setLateAlto();

        btv.imprime();
        System.out.println(btv.falar());
        btv.voar(2);

        papagaio.imprime();
        System.out.println(papagaio.falar());

        cao.imprime();
        System.out.println(cao.falar());
        cao.correr();

        vaca.imprime();
        System.out.println(vaca.falar());
        System.out.println(vaca.ordenhar());
    }
}