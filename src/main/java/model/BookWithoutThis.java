package model;

// Дослід 3: той самий конструктор, але БЕЗ this.
// Параметр затіняє поле, тому значення присвоюється самому параметру,
// а поля об'єкта лишаються зі значеннями за замовчуванням (null, 0, false).
public class BookWithoutThis {
    private String title;
    String author;
    protected int year;
    public boolean isAvailable;

    public BookWithoutThis(String title, String author, int year, boolean isAvailable) {
        title = title;
        author = author;
        year = year;
        isAvailable = isAvailable;
    }

    public void displayInfo() {
        System.out.printf("Книга без this: '%s', Автор: %s, Рік: %d, Доступна: %b%n",
            title, author, year, isAvailable);
    }
}
