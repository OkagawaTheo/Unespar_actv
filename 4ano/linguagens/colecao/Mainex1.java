import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Iterator;
import java.util.Map;
import java.util.Objects;

class Aluno {
    private int codigo;
    private String nome;
    private String telefone;
    private String endereco;

    public Aluno(int codigo, String nome, String telefone, String endereco) {
        this.codigo = codigo;
        this.nome = nome;
        this.telefone = telefone;
        this.endereco = endereco;
    }

    public String getNome() {
        return nome;
    }

    public void imprimeDados() {
        System.out.println("Código: " + codigo + " | Nome: " + nome + 
                           " | Telefone: " + telefone + " | Endereço: " + endereco);
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        Aluno aluno = (Aluno) o;
        return codigo == aluno.codigo;
    }

    @Override
    public int hashCode() {
        return Objects.hash(codigo);
    }
}

public class MainEx1 {
    public static void main(String[] args) {
        // Instanciação dos 5 alunos
        Aluno a1 = new Aluno(1, "Ana Silva", "43 99991-1111", "Rua A, 100");
        Aluno a2 = new Aluno(2, "Bruno Costa", "43 99992-2222", "Rua B, 200");
        Aluno a3 = new Aluno(3, "Carla Souza", "43 99993-3333", "Rua C, 300");
        Aluno a4 = new Aluno(4, "Daniel Lima", "43 99994-4444", "Rua D, 400");
        Aluno a5 = new Aluno(5, "Eduardo Alves", "43 99995-5555", "Rua E, 500");

        // ArrayList com 6 objetos (a1 é duplicado)
        ArrayList<Aluno> listaAlunos = new ArrayList<>();
        listaAlunos.add(a1);
        listaAlunos.add(a2);
        listaAlunos.add(a3);
        listaAlunos.add(a4);
        listaAlunos.add(a5);
        listaAlunos.add(a1); // Duplicado

        // HashSet com os nomes dos 5 alunos
        HashSet<String> nomesAlunos = new HashSet<>();
        nomesAlunos.add(a1.getNome());
        nomesAlunos.add(a2.getNome());
        nomesAlunos.add(a3.getNome());
        nomesAlunos.add(a4.getNome());
        nomesAlunos.add(a5.getNome());

        // HashMap com 7 chaves e 5 objetos (a1 e a2 são apontados por duas chaves cada)
        HashMap<String, Aluno> mapaAlunos = new HashMap<>();
        mapaAlunos.put("K1", a1);
        mapaAlunos.put("K2", a1); // Aponta para a1
        mapaAlunos.put("K3", a2);
        mapaAlunos.put("K4", a2); // Aponta para a2
        mapaAlunos.put("K5", a3);
        mapaAlunos.put("K6", a4);
        mapaAlunos.put("K7", a5);

        // Impressão do ArrayList usando for
        System.out.println("=== Lista de Alunos (ArrayList) ===");
        for (int i = 0; i < listaAlunos.size(); i++) {
            listaAlunos.get(i).imprimeDados();
        }

        // Impressão do HashSet usando Iterator
        System.out.println("\n=== Nomes dos Alunos (HashSet com Iterator) ===");
        Iterator<String> iterator = nomesAlunos.iterator();
        while (iterator.hasNext()) {
            System.out.println("Nome: " + iterator.next());
        }

        // Impressão do HashMap (chaves e dados)
        System.out.println("\n=== Mapeamento de Alunos (HashMap) ===");
        for (Map.Entry<String, Aluno> entry : mapaAlunos.entrySet()) {
            System.out.print("Chave: " + entry.getKey() + " -> ");
            entry.getValue().imprimeDados();
        }
    }
}