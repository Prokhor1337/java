package app;

import model.Book;
import model.BookWithoutThis;
import model.ModelTester;

public class Main {
    public static void main(String[] args) {
        // Дослід 1: модифікатори доступу
        ModelTester.testAccess();

        System.out.println("--- Доступ з класу Main (пакет app) ---");
        Book book1 = new Book();

        // System.out.println(book1.title);  // error: title has private access in Book
        // System.out.println(book1.author); // error: author is not public in Book; cannot be accessed from outside package
        // System.out.println(book1.year);   // error: year has protected access in Book
        System.out.println("Доступ до isAvailable (public): " + book1.isAvailable);
        System.out.println();

        // Дослід 2: три види конструкторів
        System.out.println("--- Конструктори ---");
        Book book2 = new Book("Кобзар", "Т. Шевченко", 1840, true);
        Book book3 = new Book("Тіні забутих предків", "М. Коцюбинський");

        book1.displayInfo();
        book2.displayInfo();
        book3.displayInfo();
        System.out.println();

        // Дослід 3: конструктор без this
        System.out.println("--- Конструктор без this ---");
        BookWithoutThis bookNoThis = new BookWithoutThis("Кобзар", "Т. Шевченко", 1840, true);
        bookNoThis.displayInfo();
        System.out.println();

        // Дослід 4: static-поле, статичний метод і звичайне поле
        System.out.println("--- static ---");
        System.out.println("Book.totalBooks (static, спільне): " + Book.totalBooks);
        System.out.println("Book.getTotalBooks() (статичний метод): " + Book.getTotalBooks());
        System.out.println("id: book1 = " + book1.id + ", book2 = " + book2.id + ", book3 = " + book3.id
            + " (у кожного об'єкта своє)");
        System.out.println();

        // Дослід 5: final
        System.out.println("--- final ---");
        final int localFinal = 10;
        System.out.println("book2.id (final-поле) = " + book2.id);
        System.out.println("localFinal (final-змінна) = " + localFinal);
        // book2.id = 99;   // error: cannot assign a value to final variable id
        // localFinal = 20; // error: cannot assign a value to final variable localFinal
    }
}
