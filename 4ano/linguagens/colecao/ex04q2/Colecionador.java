package ex04q2;

import java.util.HashMap;
import java.util.Map;

public class Colecionador {
    private Map<String, LatinhaCerveja> latinhas = new HashMap<>();

    public void associar(String apelido, LatinhaCerveja latinha) {
        latinhas.put(apelido, latinha);
    }

    public LatinhaCerveja buscar(String apelido) {
        return latinhas.get(apelido);
    }
}