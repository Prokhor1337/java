package service;

import java.util.List;

public class CollectionUtils {

    public static <T> void printListInfo(String label, List<T> items) {
        if (items.isEmpty()) {
            System.out.println(label + ": список порожній (розмір 0)");
            return;
        }
        T first = items.get(0);
        System.out.println(label + ": розмір = " + items.size() + ", перший елемент = " + first);
    }

    public static double sumNumbers(List<? extends Number> numbers) {
        double sum = 0.0;
        for (Number n : numbers) {
            sum += n.doubleValue();
        }
        return sum;
    }
}
