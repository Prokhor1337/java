package service;

import java.util.Locale;

public class RenewalService {
    private final PriceList priceList;
    private final EmailSender emailSender;

    public RenewalService(PriceList priceList, EmailSender emailSender) {
        this.priceList = priceList;
        this.emailSender = emailSender;
    }

    public double renew(String email, String plan, int months) {
        if (email == null || email.isBlank()) {
            throw new IllegalArgumentException("Email не може бути порожнім");
        }
        if (plan == null || plan.isBlank()) {
            throw new IllegalArgumentException("Назва тарифу не може бути порожньою");
        }
        if (months < 1 || months > 12) {
            throw new IllegalArgumentException("Кількість місяців повинна бути від 1 до 12: " + months);
        }

        double monthlyRate = priceList.getMonthlyRate(plan);
        if (monthlyRate <= 0) {
            throw new IllegalArgumentException("Тариф повинен бути більшим за 0: " + monthlyRate);
        }

        double total = months * monthlyRate;
        if (months >= 6) {
            total *= 0.90;
        }

        String receipt = String.format(Locale.US, "Передплата '%s' на %d міс.: %.2f грн", plan, months, total);
        emailSender.sendReceipt(email.strip(), receipt);
        return total;
    }
}
