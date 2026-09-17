package heranca2;

public class Funcionario extends Pessoa {
    protected String matricula;
    protected String dataAdmissao;
    protected Double salario;

    public Funcionario() {}

    public Funcionario(String nome, String cpf, String dataNasc, String matricula, String dataAdmissao, Double salario) {

        super(nome, cpf, dataNasc);
        this.matricula = matricula;
        this.dataAdmissao = dataAdmissao;
        this.salario = salario;
    }

    public String getMatricula() { return matricula; }
    public void setMatricula(String matricula) { this.matricula = matricula; }

    public String getDataAdmissao() { return dataAdmissao; }
    public void setDataAdmissao(String dataAdmissao) { this.dataAdmissao = dataAdmissao; }

    public double getSalario() { return salario; }
    public void setSalario(double salario) { this.salario = salario; }


}