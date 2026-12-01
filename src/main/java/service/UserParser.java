package service;

import exception.InvalidRecordException;
import model.User;

import java.time.LocalDate;
import java.time.format.DateTimeParseException;

public class UserParser implements RecordParser<User> {

    @Override
    public User parse(String line) throws InvalidRecordException {
        if (line == null || line.isBlank()) {
            throw new InvalidRecordException("порожній рядок");
        }
        String[] parts = line.split(";", -1);
        if (parts.length != 3) {
            throw new InvalidRecordException("очікувалось 3 поля, отримано " + parts.length);
        }

        String login = parts[0].strip();
        String fullName = parts[1].strip();

        LocalDate registrationDate;
        try {
            registrationDate = LocalDate.parse(parts[2].strip());
        } catch (DateTimeParseException e) {
            throw new InvalidRecordException("некоректна дата реєстрації: " + parts[2], e);
        }

        return new User(login, fullName, registrationDate);
    }
}
