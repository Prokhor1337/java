package app;

import container.Box;
import container.ObjectBox;
import model.Title;
import model.TitleOnlyEquals;
import model.TitleWithoutEquals;
import service.CollectionUtils;

import java.io.PrintStream;
import java.io.PrintWriter;
import java.io.StringWriter;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Collection;
import java.util.ConcurrentModificationException;
import java.util.HashSet;
import java.util.Iterator;
import java.util.LinkedList;
import java.util.List;
import java.util.Locale;
import java.util.Set;

public class Main {

    public static void main(String[] args) {
        System.setOut(new PrintStream(System.out, true, StandardCharsets.UTF_8));

        System.out.println("Практична робота № 6. Варіант 0: Тайтл стрімінгового сервісу (Title)\n");

        runTask1();
        runTask2();
        runTask3();
    }

    private static void runTask1() {
        System.out.println("Завдання 1. Узагальнені типи (Generics) та версія на Object");

        Box<Title> titleBox = new Box<>();
        titleBox.put(new Title(1, "Тіні забутих предків", 1965));
        Title storedTitle = titleBox.get();
        System.out.println("З контейнера Box<Title> отримано: " + storedTitle.getName()
                + " (id=" + storedTitle.getId() + ", рік=" + storedTitle.getYear() + ")");

        List<Title> titlesList = List.of(
                storedTitle,
                new Title(2, "Захар Беркут", 2019)
        );
        List<String> tagsList = List.of("Драма", "Історичний");
        CollectionUtils.printListInfo("Узагальнений метод для List<Title>", titlesList);
        CollectionUtils.printListInfo("Узагальнений метод для List<String>", tagsList);

        ObjectBox objBox = new ObjectBox();
        objBox.put("abc");
        try {
            Title wrongCast = readTitleFromObjectBox(objBox);
            System.out.println("Отримано з ObjectBox: " + wrongCast);
        } catch (ClassCastException e) {
            System.out.println("Помилка виконання у версії ObjectBox:");
            StringWriter sw = new StringWriter();
            e.printStackTrace(new PrintWriter(sw));
            System.out.println(sw.toString().trim());
        }

        List<Integer> integers = List.of(10, 20, 30);
        List<Double> doubles = List.of(1.5, 2.5, 3.0);
        System.out.printf(Locale.US, "Сума List<Integer> через List<? extends Number>: %.2f%n",
                CollectionUtils.sumNumbers(integers));
        System.out.printf(Locale.US, "Сума List<Double> через List<? extends Number>: %.2f%n",
                CollectionUtils.sumNumbers(doubles));
    }

    private static Title readTitleFromObjectBox(ObjectBox box) {
        return (Title) box.get();
    }

    private static void runTask2() {
        System.out.println("\nЗавдання 2. Порівняння швидкодії колекцій та видалення під час обходу");

        int initialCount = 100_000;
        int operationsCount = 1_000;

        int totalFoundChecks = 0;
        for (int run = 1; run <= 3; run++) {
            List<Title> arrayList = new ArrayList<>(initialCount);
            List<Title> linkedList = new LinkedList<>();
            Set<Title> hashSet = new HashSet<>(initialCount * 2);

            for (int i = 0; i < initialCount; i++) {
                Title item = new Title(i, "Тайтл " + i, 2000 + (i % 25));
                arrayList.add(item);
                linkedList.add(item);
                hashSet.add(item);
            }

            double arrayInsertMs = measureMiddleInserts(arrayList, operationsCount, initialCount);
            double linkedInsertMs = measureMiddleInserts(linkedList, operationsCount, initialCount);

            MeasureStats arrayContains = measureContains(arrayList, operationsCount);
            MeasureStats linkedContains = measureContains(linkedList, operationsCount);
            MeasureStats hashSetContains = measureContains(hashSet, operationsCount);
            totalFoundChecks += arrayContains.found() + linkedContains.found() + hashSetContains.found();

            System.out.printf(Locale.US,
                    "Прогін %d: ArrayList insert x1000 = %.2f мс, LinkedList insert x1000 = %.2f мс | "
                            + "contains x1000: ArrayList = %.2f мс, LinkedList = %.2f мс, HashSet = %.2f мс%n",
                    run, arrayInsertMs, linkedInsertMs,
                    arrayContains.timeMs(), linkedContains.timeMs(), hashSetContains.timeMs());
        }
        System.out.println("Успішно виконано перевірок пошуку (знайдено збігів): " + totalFoundChecks);

        System.out.println("\nВидалення елементів (рік < 2015) у циклі for-each:");
        List<Title> titlesForEach = createSampleCatalog();
        try {
            removeOldTitlesInForEach(titlesForEach);
        } catch (ConcurrentModificationException e) {
            StringWriter sw = new StringWriter();
            e.printStackTrace(new PrintWriter(sw));
            System.out.println(sw.toString().trim());
        }

        System.out.println("\nВидалення елементів (рік < 2015) через Iterator:");
        List<Title> titlesIterator = createSampleCatalog();
        Iterator<Title> iterator = titlesIterator.iterator();
        while (iterator.hasNext()) {
            Title current = iterator.next();
            if (current.getYear() < 2015) {
                iterator.remove();
            }
        }
        System.out.println("Залишилось у списку після Iterator: " + titlesIterator);
    }

    private static double measureMiddleInserts(List<Title> list, int count, int startId) {
        long t0 = System.nanoTime();
        for (int i = 0; i < count; i++) {
            int middleIndex = list.size() / 2;
            list.add(middleIndex, new Title(startId + i, "Новий " + i, 2025));
        }
        return (System.nanoTime() - t0) / 1_000_000.0;
    }

    private record MeasureStats(double timeMs, int found) {
    }

    private static MeasureStats measureContains(Collection<Title> collection, int count) {
        int found = 0;
        long t0 = System.nanoTime();
        for (int i = 0; i < count; i++) {
            if (collection.contains(new Title(50_000 + i, "Пошук", 2020))) {
                found++;
            }
        }
        double timeMs = (System.nanoTime() - t0) / 1_000_000.0;
        return new MeasureStats(timeMs, found);
    }

    private static List<Title> createSampleCatalog() {
        List<Title> list = new ArrayList<>();
        list.add(new Title(1, "Тіні забутих предків", 1965));
        list.add(new Title(2, "Плем'я", 2014));
        list.add(new Title(3, "Додому", 2019));
        list.add(new Title(4, "Памфір", 2022));
        return list;
    }

    private static void removeOldTitlesInForEach(List<Title> titles) {
        for (Title t : titles) {
            if (t.getYear() < 2015) {
                titles.remove(t);
            }
        }
    }

    private static void runTask3() {
        System.out.println("\nЗавдання 3. Поведінка HashSet та контракти equals і hashCode");

        Set<TitleWithoutEquals> setNoOverride = new HashSet<>();
        setNoOverride.add(new TitleWithoutEquals(1, "Тіні забутих предків", 1965));
        setNoOverride.add(new TitleWithoutEquals(1, "Тіні забутих предків", 1965));
        boolean containsNoOverride = setNoOverride.contains(new TitleWithoutEquals(1, "Тіні забутих предків", 1965));
        System.out.println("1) Без equals і hashCode: size = " + setNoOverride.size()
                + ", contains = " + containsNoOverride);

        Set<TitleOnlyEquals> setOnlyEquals = new HashSet<>();
        setOnlyEquals.add(new TitleOnlyEquals(1, "Тіні забутих предків", 1965));
        setOnlyEquals.add(new TitleOnlyEquals(1, "Тіні забутих предків", 1965));
        boolean containsOnlyEquals = setOnlyEquals.contains(new TitleOnlyEquals(1, "Тіні забутих предків", 1965));
        System.out.println("2) Лише equals без hashCode: size = " + setOnlyEquals.size()
                + ", contains = " + containsOnlyEquals);

        Set<Title> setBoth = new HashSet<>();
        Title first = new Title(1, "Тіні забутих предків", 1965);
        Title second = new Title(1, "Дублікат за id", 2020);
        setBoth.add(first);
        setBoth.add(second);
        boolean containsThird = setBoth.contains(new Title(1, "Інша назва", 2024));
        System.out.println("3) Перевизначено equals і hashCode: size = " + setBoth.size()
                + ", contains = " + containsThird);

        first.setId(99);
        System.out.println("4) Після зміни id об'єкта у HashSet (1 -> 99): size = " + setBoth.size()
                + ", contains(first) = " + setBoth.contains(first)
                + ", contains(new Title(99)) = " + setBoth.contains(new Title(99, "Тіні забутих предків", 1965))
                + ", contains(new Title(1)) = " + setBoth.contains(new Title(1, "Тіні забутих предків", 1965)));
    }
}
