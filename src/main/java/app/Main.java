package app;

import comparator.TitleByYearComparator;
import comparator.UserByRegistrationDateComparator;
import exception.DataLoadException;
import model.Title;
import model.User;
import service.StorageLoader;
import service.TitleParser;
import service.UserParser;
import storage.RecordStorage;

import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.Iterator;
import java.util.List;
import java.util.Locale;

public class Main {

    public static void main(String[] args) {
        System.setOut(new PrintStream(System.out, true, StandardCharsets.UTF_8));

        Path titlesPath = args.length >= 2 ? Path.of(args[0]) : Path.of("v0_titles.txt");
        Path usersPath = args.length >= 2 ? Path.of(args[1]) : Path.of("v0_users.txt");

        RecordStorage<String, Title> titleStorage = new RecordStorage<>();
        RecordStorage<String, User> userStorage = new RecordStorage<>();
        StorageLoader loader = new StorageLoader();

        try {
            StorageLoader.LoadSummary titlesSummary = loader.loadFromFile(titlesPath, new TitleParser(), titleStorage);
            StorageLoader.LoadSummary usersSummary = loader.loadFromFile(usersPath, new UserParser(), userStorage);

            processTitles(titleStorage, titlesSummary);
            System.out.println();
            processUsers(userStorage, usersSummary);
            System.out.println();
            verifyStorageProtection(titleStorage);
        } catch (DataLoadException e) {
            String causeDetail = e.getCause() != null
                    ? " (" + e.getCause().getClass().getSimpleName() + ": " + e.getCause().getMessage() + ")"
                    : "";
            System.out.println("Помилка завантаження даних: " + e.getMessage() + causeDetail);
        }
    }

    private static void processTitles(RecordStorage<String, Title> storage, StorageLoader.LoadSummary summary) {
        System.out.println("Тайтли: рядків у файлі " + summary.linesInFile()
                + ", записів у сховищі " + storage.size()
                + " (оновлено дублікатів ключа: " + summary.duplicatesReplaced() + ")");

        printTitleSearch(storage, "T-1017");
        printTitleSearch(storage, "T-2521");
        printTitleSearch(storage, "T-0000");

        List<Title> sortedTitles = storage.getSorted(new TitleByYearComparator());
        System.out.println("За роком виходу (" + sortedTitles.size() + " записів):");
        for (Title title : sortedTitles) {
            System.out.printf(Locale.US, "  %d  %s (%s, id=%s, рейтинг %.1f)%n",
                    title.getYear(), title.getName(), title.getType(), title.getId(), title.getRating());
        }
    }

    private static void printTitleSearch(RecordStorage<String, Title> storage, String key) {
        Title found = storage.findByKey(key);
        if (found == null) {
            System.out.println("Пошук " + key + ": не знайдено");
        } else {
            System.out.printf(Locale.US, "Пошук %s: %s, %d (рейтинг %.1f)%n",
                    key, found.getName(), found.getYear(), found.getRating());
        }
    }

    private static void processUsers(RecordStorage<String, User> storage, StorageLoader.LoadSummary summary) {
        System.out.println("Користувачі: рядків у файлі " + summary.linesInFile()
                + ", записів у сховищі " + storage.size()
                + " (оновлено дублікатів ключа: " + summary.duplicatesReplaced() + ")");

        printUserSearch(storage, "nova36");
        printUserSearch(storage, "rocket79");
        printUserSearch(storage, "unknown99");

        List<User> sortedUsers = storage.getSorted(new UserByRegistrationDateComparator());
        System.out.println("За датою реєстрації (" + sortedUsers.size() + " записів):");
        for (User user : sortedUsers) {
            System.out.println("  " + user.getRegistrationDate() + "  " + user.getFullName()
                    + " (логін: " + user.getLogin() + ")");
        }
    }

    private static void printUserSearch(RecordStorage<String, User> storage, String key) {
        User found = storage.findByKey(key);
        if (found == null) {
            System.out.println("Пошук " + key + ": не знайдено");
        } else {
            System.out.println("Пошук " + key + ": " + found.getFullName() + ", " + found.getRegistrationDate());
        }
    }

    private static void verifyStorageProtection(RecordStorage<String, Title> titleStorage) {
        int countedByForEach = 0;
        for (Title title : titleStorage) {
            if (title.getKey() != null) {
                countedByForEach++;
            }
        }
        System.out.println("Обхід сховища через for-each: переглянуто " + countedByForEach + " записів");

        try {
            titleStorage.getAll().clear();
        } catch (UnsupportedOperationException e) {
            System.out.println("Спроба змінити getAll() ззовні: відхилено (" + e.getClass().getSimpleName() + ")");
        }

        try {
            Iterator<Title> iterator = titleStorage.iterator();
            if (iterator.hasNext()) {
                iterator.next();
                iterator.remove();
            }
        } catch (UnsupportedOperationException e) {
            System.out.println("Спроба видалити запис через iterator.remove(): відхилено (" + e.getClass().getSimpleName() + ")");
        }

        System.out.println("Кількість записів у сховищі після спроб зміни: " + titleStorage.size());
    }
}
