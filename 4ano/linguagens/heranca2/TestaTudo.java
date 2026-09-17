package heranca2;

public class TestaTudo{
    public static void main(String[] args) {

    ChefeDepartamento chefe1 = new ChefeDepartamento();

    chefe1.setNome("Guilherme Guerino");
    chefe1.setCpf("123.456.789-00");
    chefe1.setDataNasc("15/03/1945");
    chefe1.setMatricula("1062023005010");
    chefe1.setDataAdmissao("01/02/2015");
    chefe1.setSalario(90000.00);
    chefe1.setDepartamento("Ciência da Computação");
    chefe1.setDataPromocao("10/01/2021");
    chefe1.setGratificacao(15000.00);

    Aluno aluno1 = new Aluno(
        "Lissa Kawasaki", //nome
        "876687493-67", //cpf
        "26/12/2005", //datansc
        "1223556402001" //matriucla
    );

    System.out.println("Informações do chefe do departamento:");
    chefe1.mostrarChefe();

    System.out.println("\nInformações de Aluno:");
    aluno1.mostrarAluno();
    }
}