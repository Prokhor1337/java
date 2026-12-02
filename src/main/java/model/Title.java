package model;

import exception.InvalidRecordException;

import java.util.Locale;
import java.util.Objects;

public class Title {
    private final String id;
    private final String name;
    private final String genre;
    private final int year;
    private final double rating;

    public Title(String id, String name, String genre, int year, double rating) {
        if (id == null || id.isBlank()) {
            throw new InvalidRecordException("id тайтлу не може бути порожнім");
        }
        if (name == null || name.isBlank()) {
            throw new InvalidRecordException("назва тайтлу не може бути порожньою");
        }
        if (genre == null || genre.isBlank()) {
            throw new InvalidRecordException("жанр тайтлу не може бути порожнім");
        }
        if (year < 1888 || year > 2100) {
            throw new InvalidRecordException("рік виходу поза межами 1888..2100: " + year);
        }
        if (rating < 0.0 || rating > 10.0) {
            throw new InvalidRecordException("рейтинг поза межами 0.0..10.0: " + rating);
        }
        this.id = id.strip();
        this.name = name.strip();
        this.genre = genre.strip();
        this.year = year;
        this.rating = rating;
    }

    public String getId() {
        return id;
    }

    public String getName() {
        return name;
    }

    public String getGenre() {
        return genre;
    }

    public int getYear() {
        return year;
    }

    public double getRating() {
        return rating;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) {
            return true;
        }
        if (!(o instanceof Title that)) {
            return false;
        }
        return Objects.equals(id, that.id);
    }

    @Override
    public int hashCode() {
        return Objects.hash(id);
    }

    @Override
    public String toString() {
        return String.format(Locale.US, "%s (%d), рейтинг %.1f", name, year, rating);
    }
}
