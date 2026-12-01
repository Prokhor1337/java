package service;

import exception.InvalidRecordException;
import model.StudentGrade;

public class GradeRecordParser {

    public StudentGrade parse(String rawLine) throws InvalidRecordException {
        if (rawLine == null || rawLine.isBlank()) {
            throw new InvalidRecordException("порожній рядок");
        }

        String[] parts = rawLine.split(";", -1);
        if (parts.length != 3) {
            throw new InvalidRecordException("очікувалось 3 поля, отримано " + parts.length);
        }

        String studentName = parts[0].strip();
        String subject = parts[1].strip();
        String rawGrade = parts[2].strip();

        if (rawGrade.isEmpty()) {
            throw new InvalidRecordException("оцінка не може бути порожньою");
        }

        int grade;
        try {
            grade = Integer.parseInt(rawGrade);
        } catch (NumberFormatException e) {
            throw new InvalidRecordException("\"" + rawGrade + "\" не є цілим числом", e);
        }

        return new StudentGrade(studentName, subject, grade);
    }
}
