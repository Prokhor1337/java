package app;

import exception.ImportFileException;
import service.GradeImporter;
import service.GradeRecordParser;
import service.ImportResult;

import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.InvalidPathException;
import java.nio.file.Path;

public class Main {

    public static void main(String[] args) {
        System.setOut(new PrintStream(System.out, true, StandardCharsets.UTF_8));

        if (args.length < 2) {
            System.out.println("Використання: java -jar importer.jar <вхідний_файл> <вихідний_файл>");
            return;
        }

        GradeImporter importer = new GradeImporter(new GradeRecordParser());
        try {
            Path inputPath = Path.of(args[0]);
            Path outputPath = Path.of(args[1]);

            ImportResult result = importer.importFile(inputPath, outputPath);
            System.out.println("Імпортовано: " + result.importedCount()
                    + ", відхилено: " + result.rejectedCount()
                    + ". Звіт записано у " + outputPath);
        } catch (ImportFileException e) {
            String causeDetail = e.getCause() != null
                    ? " (" + e.getCause().getClass().getSimpleName() + ": " + e.getCause().getMessage() + ")"
                    : "";
            System.out.println("Помилка: " + e.getMessage() + causeDetail);
        } catch (InvalidPathException e) {
            System.out.println("Помилка: некоректний шлях до файлу (" + e.getReason() + ")");
        }
    }
}
