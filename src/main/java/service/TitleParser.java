package service;

import exception.InvalidRecordException;
import model.Title;

public class TitleParser implements RecordParser<Title> {

    @Override
    public Title parse(String line) throws InvalidRecordException {
        if (line == null || line.isBlank()) {
            throw new InvalidRecordException("порожній рядок");
        }
        String[] parts = line.split(";", -1);
        if (parts.length != 5) {
            throw new InvalidRecordException("очікувалось 5 полів, отримано " + parts.length);
        }

        String id = parts[0].strip();
        String name = parts[1].strip();
        String type = parts[2].strip();

        int year;
        try {
            year = Integer.parseInt(parts[3].strip());
        } catch (NumberFormatException e) {
            throw new InvalidRecordException("некоректний рік: " + parts[3], e);
        }

        double rating;
        try {
            rating = Double.parseDouble(parts[4].strip());
        } catch (NumberFormatException e) {
            throw new InvalidRecordException("некоректний рейтинг: " + parts[4], e);
        }

        return new Title(id, name, type, year, rating);
    }
}
