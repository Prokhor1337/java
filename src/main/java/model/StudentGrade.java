package model;

import exception.InvalidRecordException;

public class StudentGrade {
    private final String studentName;
    private final String subject;
    private final int grade;

    public StudentGrade(String studentName, String subject, int grade) throws InvalidRecordException {
        if (studentName == null || studentName.isBlank()) {
            throw new InvalidRecordException("ПІБ не може бути порожнім");
        }
        if (subject == null || subject.isBlank()) {
            throw new InvalidRecordException("назва предмета не може бути порожньою");
        }
        if (grade < 0 || grade > 100) {
            throw new InvalidRecordException("оцінка " + grade + " поза межами 0..100");
        }
        this.studentName = studentName.strip();
        this.subject = subject.strip();
        this.grade = grade;
    }

    public String getStudentName() {
        return studentName;
    }

    public String getSubject() {
        return subject;
    }

    public int getGrade() {
        return grade;
    }
}
