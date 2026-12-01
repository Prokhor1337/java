package app;

import model.Title;
import service.TitleService;

import java.io.PrintStream;
import java.io.PrintWriter;
import java.io.StringWriter;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.NoSuchElementException;
import java.util.Optional;
import java.util.stream.Stream;

public class Main {

    public static void main(String[] args) {
        System.setOut(new PrintStream(System.out, true, StandardCharsets.UTF_8));

        List<Title> titles = List.of(
                new Title("T-7161", "Зоотрополіс", 2016),
                new Title("T-1017", "Назад у майбутнє", 1985),
                new Title("T-6389", "Дюна: Частина друга", 2024),
                new Title("T-2951", "Головоломка", 2015),
                new Title("T-2521", "Матриця", 1999),
                new Title("T-3625", "Іграшкова історія 4", 2019),
                new Title("T-6145", "Шрек", 2001),
                new Title("T-8507", "Дюна", 2021),
                new Title("T-1270", "Час пригод", 2010)
        );

        TitleService service = new TitleService();

        runTask1(titles, service);
        runTask2(titles, service);
        runTask3(titles, service);
    }

    private static void runTask1(List<Title> titles, TitleService service) {
        System.out.println("Завдання 1. Сортування списку трьома способами");

        List<Title> sortedAnon = service.sortWithAnonymousClass(titles);
        System.out.println("1) Анонімний клас: " + sortedAnon);

        List<Title> sortedLambda = service.sortWithLambda(titles);
        System.out.println("2) Лямбда-вираз: " + sortedLambda);

        List<Title> sortedMethodRef = service.sortWithMethodReference(titles);
        System.out.println("3) Comparator.comparingInt: " + sortedMethodRef);
    }

    private static void runTask2(List<Title> titles, TitleService service) {
        System.out.println("\nЗавдання 2. Цикл for-each проти Stream API та лінивість peek");

        List<String> loopResult = service.getTitlesAfterYearLoop(titles, 2015);
        List<String> streamResult = service.getTitlesAfterYearStream(titles, 2015);

        System.out.println("Цикл (рік > 2015): " + loopResult);
        System.out.println("Потік (рік > 2015): " + streamResult);
        System.out.println("Результати збігаються: " + loopResult.equals(streamResult));

        System.out.println("\nЗапуск конвеєра з peek БЕЗ термінальної операції:");
        Stream<String> lazyStream = service.createLazyPipelineWithPeek(titles, 2015);
        System.out.println("Об'єкт Stream створено (чи виконався peek вище?): " + (lazyStream != null));

        System.out.println("\nЗапуск конвеєра з peek ТА термінальною операцією toList():");
        List<String> materialized = service.executePipelineWithPeek(titles, 2015);
        System.out.println("Результат після термінальної операції: " + materialized);
    }

    private static void runTask3(List<Title> titles, TitleService service) {
        System.out.println("\nЗавдання 3. Пошук через Optional (get проти orElse)");

        Optional<Title> missingTitle = service.findFirstBeforeYear(titles, 1950);
        System.out.println("Результат пошуку до 1950 року: " + missingTitle);

        try {
            Title value = readWithGet(missingTitle);
            System.out.println("Знайдено через get(): " + value);
        } catch (NoSuchElementException e) {
            System.out.println("Виняток при виклику get() на порожньому Optional:");
            StringWriter sw = new StringWriter();
            e.printStackTrace(new PrintWriter(sw));
            System.out.println(sw.toString().trim());
        }

        String missingName = missingTitle.map(Title::getName).orElse("не знайдено");
        System.out.println("Пошук без результату (map + orElse): " + missingName);

        Optional<Title> foundAfter2015 = service.findFirstAfterYear(titles, 2015);
        String foundName = foundAfter2015.map(Title::getName).orElse("не знайдено");
        System.out.println("Пошук за умовою досліду 2 (рік > 2015, map + orElse): " + foundName);
    }

    @SuppressWarnings("OptionalGetWithoutIsPresent")
    private static Title readWithGet(Optional<Title> optional) {
        return optional.get();
    }
}
