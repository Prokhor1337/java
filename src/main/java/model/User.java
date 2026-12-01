package model;

import exception.InvalidRecordException;

import java.time.LocalDate;
import java.util.Objects;

public class User implements Keyed<String> {
    private final String login;
    private final String fullName;
    private final LocalDate registrationDate;

    public User(String login, String fullName, LocalDate registrationDate) throws InvalidRecordException {
        if (login == null || login.isBlank()) {
            throw new InvalidRecordException("логін не може бути порожнім");
        }
        if (fullName == null || fullName.isBlank()) {
            throw new InvalidRecordException("ПІБ користувача не може бути порожнім");
        }
        if (registrationDate == null) {
            throw new InvalidRecordException("дата реєстрації не може бути null");
        }
        this.login = login.strip();
        this.fullName = fullName.strip();
        this.registrationDate = registrationDate;
    }

    @Override
    public String getKey() {
        return login;
    }

    public String getLogin() {
        return login;
    }

    public String getFullName() {
        return fullName;
    }

    public LocalDate getRegistrationDate() {
        return registrationDate;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) {
            return true;
        }
        if (!(o instanceof User that)) {
            return false;
        }
        return Objects.equals(login, that.login);
    }

    @Override
    public int hashCode() {
        return Objects.hash(login);
    }

    @Override
    public String toString() {
        return login + ": " + fullName + " (реєстрація " + registrationDate + ")";
    }
}
