package service;

import exception.ImportFileException;
import exception.InvalidRecordException;
import model.StudentGrade;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.FileInputStream;
import java.io.FileNotFoundException;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.Locale;

public class GradeImporter {

    private final GradeRecordParser parser;

    public GradeImporter(GradeRecordParser parser) {
        this.parser = parser;
    }

    public ImportResult importFile(Path inputPath, Path outputPath) throws ImportFileException {
        int importedCount = 0;
        int rejectedCount = 0;
        long gradeSum = 0;
        int minGrade = Integer.MAX_VALUE;
        int maxGrade = Integer.MIN_VALUE;

        try (BufferedReader reader = new BufferedReader(
                new InputStreamReader(new FileInputStream(inputPath.toFile()), StandardCharsets.UTF_8))) {

            String header = reader.readLine();
            if (header == null) {
                throw new ImportFileException("файл " + inputPath + " порожній");
            }

            String line;
            int lineNumber = 1;
            while ((line = reader.readLine()) != null) {
                lineNumber++;
                try {
                    StudentGrade record = parser.parse(line);
                    int grade = record.getGrade();
                    importedCount++;
                    gradeSum += grade;
                    if (grade < minGrade) {
                        minGrade = grade;
                    }
                    if (grade > maxGrade) {
                        maxGrade = grade;
                    }
                } catch (InvalidRecordException e) {
                    rejectedCount++;
                    System.out.println("Рядок " + lineNumber + ": " + formatExceptionDetail(e));
                }
            }
        } catch (FileNotFoundException e) {
            throw new ImportFileException("файл " + inputPath + " не знайдено", e);
        } catch (IOException e) {
            throw new ImportFileException("помилка читання файлу " + inputPath, e);
        }

        double averageGrade = importedCount > 0 ? (double) gradeSum / importedCount : 0.0;
        int finalMin = importedCount > 0 ? minGrade : 0;
        int finalMax = importedCount > 0 ? maxGrade : 0;

        ImportResult result = new ImportResult(importedCount, rejectedCount, averageGrade, finalMin, finalMax);
        writeReport(outputPath, result);
        return result;
    }

    private void writeReport(Path outputPath, ImportResult result) throws ImportFileException {
        try (BufferedWriter writer = new BufferedWriter(
                new OutputStreamWriter(new FileOutputStream(outputPath.toFile()), StandardCharsets.UTF_8))) {

            writer.write("Підсумковий звіт імпорту оцінок студентів");
            writer.newLine();
            writer.write("Кількість імпортованих записів: " + result.importedCount());
            writer.newLine();
            writer.write("Кількість відхилених записів: " + result.rejectedCount());
            writer.newLine();
            if (result.importedCount() > 0) {
                writer.write(String.format(Locale.US, "Середній бал: %.2f", result.averageGrade()));
                writer.newLine();
                writer.write("Мінімальний бал: " + result.minGrade());
                writer.newLine();
                writer.write("Максимальний бал: " + result.maxGrade());
                writer.newLine();
            } else {
                writer.write("Валідні записи відсутні.");
                writer.newLine();
            }
        } catch (IOException e) {
            throw new ImportFileException("не вдалося записати звіт у файл " + outputPath, e);
        }
    }

    private String formatExceptionDetail(Throwable exception) {
        if (exception.getCause() == null) {
            return exception.getMessage();
        }
        return exception.getMessage() + " (" + exception.getCause().getClass().getSimpleName()
                + ": " + exception.getCause().getMessage() + ")";
    }
}
