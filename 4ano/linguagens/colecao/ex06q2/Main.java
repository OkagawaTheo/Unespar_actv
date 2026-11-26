package ex06q2;

public class Main {
    public static void main(String[] args) {
        double a = 1;
        double b = -3;
        double c = 2;

        double x = Math.pow(a, 2) + Math.pow(b, 2);

        double d = Math.pow(b, 2) - 4 * a * c;
        double xPositivo = (-b + Math.sqrt(d)) / (2 * a);

        System.out.println("x = " + x);
        System.out.println("xPositivo = " + xPositivo);
    }
}