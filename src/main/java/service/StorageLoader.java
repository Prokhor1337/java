package service;

import exception.DataLoadException;
import exception.InvalidRecordException;
import model.Keyed;
import storage.RecordStorage;

import java.io.BufferedReader;
import java.io.FileInputStream;
import java.io.FileNotFoundException;
import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;

public class StorageLoader {

    public record LoadSummary(int linesInFile, int duplicatesReplaced) {
    }

    public <K, T extends Keyed<K>> LoadSummary loadFromFile(
            Path filePath,
            RecordParser<T> parser,
            RecordStorage<K, T> storage
    ) throws DataLoadException {
        int dataLines = 0;
        int duplicatesReplaced = 0;

        try (BufferedReader reader = new BufferedReader(
                new InputStreamReader(new FileInputStream(filePath.toFile()), StandardCharsets.UTF_8))) {

            String header = reader.readLine();
            if (header == null) {
                throw new DataLoadException("Файл " + filePath + " порожній");
            }

            String line;
            int lineNumber = 1;
            while ((line = reader.readLine()) != null) {
                lineNumber++;
                dataLines++;
                try {
                    T record = parser.parse(line);
                    if (storage.save(record)) {
                        duplicatesReplaced++;
                    }
                } catch (InvalidRecordException e) {
                    System.out.println("Попередження (рядок " + lineNumber + "): " + e.getMessage());
                }
            }
        } catch (FileNotFoundException e) {
            throw new DataLoadException("Файл " + filePath + " не знайдено", e);
        } catch (IOException e) {
            throw new DataLoadException("Помилка читання файлу " + filePath, e);
        }

        return new LoadSummary(dataLines, duplicatesReplaced);
    }
}
