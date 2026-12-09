package model;

public class BadReportService {
    private final TextFormatter formatter = new TextFormatter();

    public String generateReport(String title, String content) {
        return formatter.format(title, content);
    }
}
