
import java.time.Period;

// 1: Abstração para a computação significa isolar a lógica essencial de uma entidade ou processo do mundo real, mantendo apenas características essenciais para se traduzir em um modelo computacional eficiente. Em um sistema de biblioteca, podemos representar uma classe Livro que contenha as informações essenciais para o armazenamento correto de todos os livros. Características essenciais podem ser: título, autor, ano de publicação, número de páginas, gênero e/ou sub-gênero, código; não essenciais a serem desconsiderados em código são cor de capa, peso em gramas, tipo de papel, dimensões do livro, etc.

// conceito geral A POO gira em torno de uma classe. O conceito principal se baseia em abstrair entidades reais em classes (unidades básicas em um programa com POO) e focar na arquitetura e modelagem da lógica de funcionamento.


// 2) Classe é em POO uma estrutura ou molde que especifica quais atributos e comportamentos uma entidade possuirá. Um objeto é a instância concreta dessa classe criada na memória do computador.

// codigo aluno
public class Aluno{
    public String nome;
    public String matricula;
    public double mediaFinal;

    // Construtor
    public Aluno(String nome, String matricula, double mediaFinal){
        this.nome = nome;
        this.matricula = matricula;
        this.mediaFinal = mediaFinal;
    }
}

// Essa classe pode guardar informações de diferentes alunos por conta da capacidade de abstração. O código cria informações que todos os alunos possuem, e ao criar um modelo genérico, permite armazenar na memória do computador diferentes instâncias de diferentes alunos, todos com as mesmas categorias de informação porém preenchidos com seus dados pessoais.

// 3) Abstração significa traduzir em código entidades reais, focando em propriedades essenciais. Caso útil seria modelar o funcionamento de um processador de pagamentos, uma classe que traduz o comportamento essencial que o sistema necessita e implementação de diferentes formas de pagamento que utilizam a mesma lógica de processamento.

// Encapsulamento significa proteger objetos do acesso direto ao seu estado interno. Caso útil: bloquear modificações arbitrárias no saldo de uma conta bancária

// Herança é um mecanismo que permite uma subclasse herdar atributos e métodos de uma superclasse e extender ou modificar suas propriedades. Um caso útil seria a hierarquização de funcionários de uma empresa, uma subclasse Professor que compartilha dados comuns com outra subclasse TecnicoInformatica e herdam da superclasse Funcionário.

//4

public class ContaBancaria{
    private String titular;
    private double saldo;

    public ContaBancaria(String titular, double saldo){
        this.titular = titular;
        this.saldo = saldo;
    }
}

// 4a) Seria inadequado permitir qualquer classe de alterar o saldo por questões de segurança. Quem deve ter permissão para alterar dados sensíveis como saldo e titular é a propria classe ContaBancaria

//4b) Proponha métodos que permitam consultar o saldo, depositar valores e realizar saques.

public class ContaBancaria{
    private String titular;
    private double saldo;

    public ContaBancaria(String titular, double saldo){
        this.titular = titular;
        this.saldo = saldo;
    }

    public String getTitular() {
        return titular;
    }

    public double getSaldo(){
        return saldo;
    }

    public void depositar(double valor){
        this.saldo += valor;
    }

    public boolean sacar(double valor){
        if (valor > 0 && valor <= this.saldo){
            this.saldo -= valor;
            return true;
        }
        return false;
    }

}
// 4c) O código aplica encapsulamento ao proteger informações essenciais título e saldo de modificações externas à classe.


//5) 
public class Produto{
    private String nome;
    private double preco;
    private int quantidadeEstoque;

    public Produto(String nome, double preco, int quantidadeEstoque){
        this.nome = nome;
        this.preco = preco;
        this.quantidadeEstoque = quantidadeEstoque;
    }

    public String getNome(){
        return nome;
    }

    public double getPreco(){
        return preco;
    }

    public int getQuantidadeEstoque(){
        return quantidadeEstoque;
    }

    public void addEstoque(int quantidade){
        this.quantidadeEstoque += quantidade;
    }

    public boolean calcularVenda(int quantidade){
        if (quantidade >  0 && quantidade <= this.quantidadeEstoque){
            this.quantidadeEstoque -= quantidade;
            return true;
        } 
        else {System.out.println("Quantidade inválida");
        }
    }

    public double calcularTodoEstoque(){
        return this.preco * this.quantidadeEstoque;
    }
}

// 6) Atributos são dados primitivos da classe, métodos são ações que um objeto pode executar e construtores servem para instaciar objetos da classe na memória.

public class Retangulo{
    double largura;
    double altura;

    public Retangulo(double largura, double altura){
        this.largura = largura;
        this.altura = altura;
    }

    public double calcularArea(double largura, double altura){
        return this.largura*this.altura;
    }

    public double calcularPerimetro(){
        return 2 * (this.largura + this.altura);
    }

}


// 7) Public dá acesso publico, permite acesso por qualquer classe; private restringe acesso direto externo à classe pertencente; protected permite acesso para a própria classe, mesmo pacote e para subclasses. A subclasse Aluno pode acessar atributos public e protected da classe mãe Pessoa. atributos private não são acessados pela subclasse.


//8) Os três métodos podem coexistir por conta do conceito de sobrecarga de métodos. Ele permite múltiplos métodos compartilhem o mesmo nome contanto que possuam parâmetros diferentes. Exatamente por isso que o Java sabe qual executar, ele diferencia o método pelo tipo primitivo do parâmetro inserido.


//9 Método main serve para instruir a JVM de qual arquivo começar a execução. Para <public static void main String[] args:
// public permite a JVm acessar o método de fora da classe; static void invoca o método diretamente pela classe, sem precisar declarar uma instância; main é o nome padrão e reconhecido pela JVm e String[] args é um array de textos que recebe parâmetros ou argumentos passados por CLI durante a execução


//16

abstract class Pagamento{
    protected double valor;

    public Pagamento(double valor){
        this.valor = valor;
    }

    public abstract void ProcessarPagamento();

}

public class CartaoCredito extends Pagamento{
    private String numeroCartao;

    public CartaoCredito(double valor, String numeroCartao){
        super(valor);
        this.numeroCartao = numeroCartao;
    }

    @Override
    public void ProcessarPagamento(){
        System.out.println("Pagamento no cartão");
    }
}

public class Boleto extends Pagamento{
    private String codigoBarra;

    public Boleto(double valor, String codigoBarra){
        super(valor);
        this.codigoBarra = codigoBarra;
    }

    @Override
    public void ProcessarPagamento(){
        System.out.println("Pagamento por boleto!");
    }
}

// O conceito de polimorfismo ajuda a economizar linhas de código, permite uma lógica abstrata de pagamento ser executada de acordo com o tipo de pagamento. A lógica e implementação é uma só e o que muda é a entrada de parâmetro.


