package service;

import model.Title;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.Optional;
import java.util.stream.Stream;

public class TitleService {

    public List<Title> sortWithAnonymousClass(List<Title> titles) {
        List<Title> copy = new ArrayList<>(titles);
        copy.sort(new Comparator<Title>() {
            @Override
            public int compare(Title a, Title b) {
                return Integer.compare(a.getYear(), b.getYear());
            }
        });
        return copy;
    }

    public List<Title> sortWithLambda(List<Title> titles) {
        List<Title> copy = new ArrayList<>(titles);
        copy.sort((a, b) -> Integer.compare(a.getYear(), b.getYear()));
        return copy;
    }

    public List<Title> sortWithMethodReference(List<Title> titles) {
        List<Title> copy = new ArrayList<>(titles);
        copy.sort(Comparator.comparingInt(Title::getYear));
        return copy;
    }

    public List<String> getTitlesAfterYearLoop(List<Title> titles, int minYear) {
        List<String> result = new ArrayList<>();
        for (Title title : titles) {
            if (title.getYear() > minYear) {
                result.add(title.getName());
            }
        }
        return result;
    }

    public List<String> getTitlesAfterYearStream(List<Title> titles, int minYear) {
        return titles.stream()
                .filter(t -> t.getYear() > minYear)
                .map(Title::getName)
                .toList();
    }

    public Stream<String> createLazyPipelineWithPeek(List<Title> titles, int minYear) {
        return titles.stream()
                .filter(t -> t.getYear() > minYear)
                .peek(t -> System.out.println("peek: " + t.getId() + " " + t.getName()))
                .map(Title::getName);
    }

    public List<String> executePipelineWithPeek(List<Title> titles, int minYear) {
        return createLazyPipelineWithPeek(titles, minYear).toList();
    }

    public Optional<Title> findFirstBeforeYear(List<Title> titles, int maxYear) {
        return titles.stream()
                .filter(t -> t.getYear() < maxYear)
                .findFirst();
    }

    public Optional<Title> findFirstAfterYear(List<Title> titles, int minYear) {
        return titles.stream()
                .filter(t -> t.getYear() > minYear)
                .findFirst();
    }
}
