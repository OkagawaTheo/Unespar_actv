package ex04q1;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Iterator;

public class Main {
    public static void main(String[] args) {
        Aluno a1 = new Aluno(1, "Ana", "4399999-1111", "Rua A, 10");
        Aluno a2 = new Aluno(2, "Bruno", "4399999-2222", "Rua B, 20");
        Aluno a3 = new Aluno(3, "Carla", "4399999-3333", "Rua C, 30");
        Aluno a4 = new Aluno(4, "Diego", "4399999-4444", "Rua D, 40");
        Aluno a5 = new Aluno(5, "Elisa", "4399999-5555", "Rua E, 50");

        ArrayList<Aluno> lista = new ArrayList<>();
        lista.add(a1);
        lista.add(a2);
        lista.add(a3);
        lista.add(a4);
        lista.add(a5);
        lista.add(a1);

        HashSet<String> nomes = new HashSet<>();
        nomes.add(a1.getNome());
        nomes.add(a2.getNome());
        nomes.add(a3.getNome());
        nomes.add(a4.getNome());
        nomes.add(a5.getNome());

        HashMap<String, Aluno> mapa = new HashMap<>();
        mapa.put("chave1", a1);
        mapa.put("chave2", a1);
        mapa.put("chave3", a2);
        mapa.put("chave4", a2);
        mapa.put("chave5", a3);
        mapa.put("chave6", a4);
        mapa.put("chave7", a5);

        System.out.println("=== ArrayList ===");
        for (int i = 0; i < lista.size(); i++) {
            lista.get(i).imprimeDados();
        }

        System.out.println("=== HashSet ===");
        Iterator<String> it = nomes.iterator();
        while (it.hasNext()) {
            System.out.println(it.next());
        }

        System.out.println();
        System.out.println("=== HashMap ===");
        for (String chave : mapa.keySet()) {
            System.out.println("Chave: " + chave);
            mapa.get(chave).imprimeDados();
        }
    }
}