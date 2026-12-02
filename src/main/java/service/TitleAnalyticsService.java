package service;

import exception.DataLoadException;
import exception.InvalidRecordException;
import model.Title;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.NoSuchFileException;
import java.nio.file.Path;
import java.util.Comparator;
import java.util.DoubleSummaryStatistics;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.TreeMap;
import java.util.stream.Collectors;
import java.util.stream.Stream;

public class TitleAnalyticsService {

    private final TitleParser parser;

    public TitleAnalyticsService(TitleParser parser) {
        this.parser = parser;
    }

    public List<Title> loadAllTitles(Path filePath) throws DataLoadException {
        try (Stream<String> lines = Files.lines(filePath, StandardCharsets.UTF_8)) {
            return lines
                    .skip(1)
                    .filter(line -> !line.isBlank())
                    .map(parser::parse)
                    .toList();
        } catch (NoSuchFileException e) {
            throw new DataLoadException("файл " + filePath + " не знайдено", e);
        } catch (IOException e) {
            throw new DataLoadException("помилка читання файлу " + filePath, e);
        } catch (InvalidRecordException e) {
            throw new DataLoadException("помилка формату запису: " + e.getMessage(), e);
        }
    }

    public List<Title> deduplicate(List<Title> titles) {
        return titles.stream()
                .distinct()
                .toList();
    }

    public Map<String, DoubleSummaryStatistics> summarizeByGenre(List<Title> titles) {
        return titles.stream()
                .collect(Collectors.groupingBy(
                        Title::getGenre,
                        TreeMap::new,
                        Collectors.summarizingDouble(Title::getRating)
                ));
    }

    public List<Title> getTop5ByRating(List<Title> titles) {
        return titles.stream()
                .sorted(Comparator.comparingDouble(Title::getRating)
                        .reversed()
                        .thenComparing(Title::getId))
                .limit(5)
                .toList();
    }

    public Optional<Title> findById(List<Title> titles, String id) {
        return titles.stream()
                .filter(title -> title.getId().equals(id))
                .findFirst();
    }
}
