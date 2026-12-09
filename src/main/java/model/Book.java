package model;

public class Book {
    private String title;            // private: доступне лише всередині Book
    String author;                   // default: доступне в межах пакета model
    protected int year;              // protected: пакет model + класи-нащадки
    public boolean isAvailable;      // public: доступне звідусіль

    public static int totalBooks = 0; // static: одне спільне поле для всіх об'єктів
    public final int id;              // final: задається лише один раз у конструкторі

    // Конструктор 1: без параметрів, задає типові значення
    public Book() {
        this.title = "Невідома назва";
        this.author = "Невідомий автор";
        this.year = 2000;
        this.isAvailable = false;

        totalBooks++;
        this.id = totalBooks;
    }

    // Конструктор 2: з параметрами, this відокремлює поле від однойменного параметра
    public Book(String title, String author, int year, boolean isAvailable) {
        this.title = title;
        this.author = author;
        this.year = year;
        this.isAvailable = isAvailable;

        totalBooks++;
        this.id = totalBooks;
    }

    // Конструктор 3: викликає конструктор 2 через this(...)
    public Book(String title, String author) {
        this(title, author, 2026, true);
    }

    // Статичний метод: викликається через ім'я класу Book.getTotalBooks()
    public static int getTotalBooks() {
        return totalBooks;
    }

    public void displayInfo() {
        System.out.printf("Книга [ID: %d]: '%s', Автор: %s, Рік: %d, Доступна: %b%n",
            id, title, author, year, isAvailable);
    }
}
