package model;

public class Subscription {
    private static final double MONTHLY_RATE = 199.0;
    private static final double DISCOUNT_MULTIPLIER = 0.90;

    public static double price(int months) {
        if (months < 1 || months > 12) {
            throw new IllegalArgumentException("Кількість місяців повинна бути від 1 до 12: " + months);
        }
        double total = months * MONTHLY_RATE;
        if (months >= 6) {
            total *= DISCOUNT_MULTIPLIER;
        }
        return total;
    }
}
