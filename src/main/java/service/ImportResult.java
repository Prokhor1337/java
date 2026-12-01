package service;

public record ImportResult(
        int importedCount,
        int rejectedCount,
        double averageGrade,
        int minGrade,
        int maxGrade
) {
}
