package app;

import exception.DataLoadException;
import model.Title;
import service.TitleAnalyticsService;
import service.TitleParser;

import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.InvalidPathException;
import java.nio.file.Path;
import java.util.DoubleSummaryStatistics;
import java.util.List;
import java.util.Locale;
import java.util.Map;

public class Main {

    public static void main(String[] args) {
        System.setOut(new PrintStream(System.out, true, StandardCharsets.UTF_8));

        if (args.length < 2) {
            System.out.println("Використання: java -jar report.jar <шлях_до_файлу> <ключ_id>");
            return;
        }

        TitleAnalyticsService service = new TitleAnalyticsService(new TitleParser());
        try {
            Path filePath = Path.of(args[0]);
            String searchKey = args[1].strip();

            List<Title> allTitles = service.loadAllTitles(filePath);
            List<Title> uniqueTitles = service.deduplicate(allTitles);

            System.out.println("Рядків у файлі: " + allTitles.size()
                    + ", унікальних записів: " + uniqueTitles.size());

            Map<String, DoubleSummaryStatistics> genreSummary = service.summarizeByGenre(uniqueTitles);
            System.out.println("Жанри (кількість, середній рейтинг):");
            genreSummary.forEach((genre, stats) -> System.out.printf(
                    Locale.US, "  %-12s %2d  %.2f%n", genre, stats.getCount(), stats.getAverage()));

            List<Title> top5 = service.getTop5ByRating(uniqueTitles);
            System.out.println("Топ-5 за рейтингом:");
            top5.forEach(title -> System.out.printf(
                    Locale.US, "  %.1f  %-6s  %s%n", title.getRating(), title.getId(), title.getName()));

            String searchResult = service.findById(uniqueTitles, searchKey)
                    .map(Title::toString)
                    .orElse("не знайдено");
            System.out.println("Пошук " + searchKey + ": " + searchResult);
        } catch (DataLoadException e) {
            System.out.println("Помилка: " + e.getMessage());
        } catch (InvalidPathException e) {
            System.out.println("Помилка: некоректний шлях до файлу (" + e.getReason() + ")");
        }
    }
}
