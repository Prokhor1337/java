import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_report(output_path):
    doc = docx.Document()

    section = doc.sections[0]
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(0.8)

    def add_p(text, font_name="Times New Roman", font_size=13, bold=False, italic=False,
              align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.15, space_after=Pt(4)):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.line_spacing = line_spacing
        p.paragraph_format.space_after = space_after
        run = p.add_run(text)
        run.font.name = font_name
        run.font.size = Pt(font_size)
        run.bold = bold
        run.italic = italic
        return p

    def add_code_text(code_text):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.25)
        p.paragraph_format.line_spacing = 1.05
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(code_text.strip())
        run.font.name = "Consolas"
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(30, 30, 30)
        return p

    # Титульна сторінка
    add_p("Державний університет інформаційно-комунікаційних технологій\nКафедра технологій цифрового розвитку",
          font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=Pt(36))

    for _ in range(3):
        add_p("", space_after=Pt(10))

    add_p("З В І Т", font_size=18, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=Pt(12))
    add_p("з лабораторної роботи № 6\nКПЗ Java", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=Pt(14))
    add_p("Тема 6. Узагальнення (Generics) та Collections Framework.\nУзагальнене сховище записів предметної області",
          font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=Pt(40))

    for _ in range(4):
        add_p("", space_after=Pt(10))

    add_p("Виконав: студент групи ТЦР-31", font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=Pt(4))
    add_p("Прізвище: Чертілін П. О.", font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=Pt(4))
    add_p("Перевірив: Ніщеменко Д. О.", font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=Pt(30))

    for _ in range(4):
        add_p("", space_after=Pt(10))

    add_p("Київ – 2026", font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=Pt(10))

    doc.add_page_break()

    # Основна частина
    add_p("Лабораторна робота № 6. Узагальнене сховище записів предметної області",
          font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=Pt(8))

    add_p("Мета роботи: Формування навичок проєктування узагальнених класів і вибору структур даних Collections Framework під вимоги задачі: пошуку за ключем, усунення дублікатів, упорядкування за різними критеріями та захисту внутрішнього стану об'єкта, що зберігає колекції.",
          font_size=12, space_after=Pt(8))

    add_p("Завдання за варіантом: Варіант 0 (25)", font_size=12, bold=True, space_after=Pt(4))
    add_p("Сервіс: стрімінг. Типи записів: titles (ключ: id тайтлу, сортування: рік виходу) та users (ключ: логін, сортування: дата реєстрації). Лямбда-вирази та Stream API не використовуються.",
          font_size=12, space_after=Pt(12))

    add_p("Ключові фрагменти коду та пояснення архітектурних рішень", font_size=13, bold=True, space_after=Pt(8))

    # 1. Узагальнений контракт Keyed та доменні класи
    add_p("1. Інтерфейс Keyed<K> і моделі Title та User (без приведення типів)", font_size=12, bold=True, space_after=Pt(4))
    add_code_text("""public interface Keyed<K> {
    K getKey();
}

public class Title implements Keyed<String> {
    private final String id;
    private final String name;
    private final String type;
    private final int year;
    private final double rating;
    ...
    @Override
    public String getKey() {
        return id;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof Title that)) return false;
        return Objects.equals(id, that.id);
    }

    @Override
    public int hashCode() {
        return Objects.hash(id);
    }
}""")
    add_p("Пояснення: Інтерфейс Keyed<K> визначає спільний контракт отримання ключа довільного типу K. Класи Title та User реалізують Keyed<String> (повертають id і login відповідно) та перевизначають equals і hashCode за ключем. Завдяки обмеженню параметра типу <K, T extends Keyed<K>> одне сховище працює з обома типами записів без жодного приведення типів у клієнтському коді.",
          font_size=12, space_after=Pt(8))

    # 2. Узагальнене сховище RecordStorage
    add_p("2. Узагальнене сховище RecordStorage<K, T extends Keyed<K>> та вибір колекцій", font_size=12, bold=True, space_after=Pt(4))
    add_code_text("""public class RecordStorage<K, T extends Keyed<K>> implements Iterable<T> {
    private final Map<K, T> records = new LinkedHashMap<>();

    public boolean save(T item) {
        if (item == null || item.getKey() == null) {
            throw new IllegalArgumentException("Запис і його ключ не можуть бути null");
        }
        boolean replaced = records.containsKey(item.getKey());
        records.put(item.getKey(), item);
        return replaced;
    }

    public T findByKey(K key) {
        if (key == null) return null;
        return records.get(key);
    }

    public Collection<T> getAll() {
        return Collections.unmodifiableCollection(records.values());
    }

    public List<T> getSorted(Comparator<? super T> comparator) {
        if (comparator == null) {
            throw new IllegalArgumentException("Компаратор не може бути null");
        }
        List<T> sorted = new ArrayList<>(records.values());
        sorted.sort(comparator);
        return Collections.unmodifiableList(sorted);
    }

    @Override
    public Iterator<T> iterator() {
        return Collections.unmodifiableCollection(records.values()).iterator();
    }
}""")
    add_p("Пояснення:\n"
          "• Вибір колекції: всередині сховища використано LinkedHashMap<K, T>. Це забезпечує пошук за ключем (findByKey) за константний час O(1) без перебору всіх записів, а також зберігає порядок завантаження при звичайному обході.\n"
          "• Поведінка з повтором ключа: обрано стратегію оновлення (records.put перезаписує старий запис новішим). Це обґрунтовано вмістом файлів: наприклад, у v0_titles.txt тайтл T-2521 (Матриця) трапляється двічі — спершу з рейтингом 6.8, а пізніше з актуальним 7.7, а в v0_users.txt користувач rocket79 має оновлену дату реєстрації (2025-06-13 замість 2023-07-25). Дублікати не створюються (37 унікальних записів із 40 рядків у кожному файлі).\n"
          "• Захист внутрішнього стану та for-each: сховище реалізує Iterable<T>, але метод iterator() повертає ітератор від Collections.unmodifiableCollection(records.values()), а метод getAll() також повертає незмінне подання. Спроби змінити колекцію ззовні через clear() або iterator.remove() блокуються винятком UnsupportedOperationException.",
          font_size=12, space_after=Pt(8))

    # 3. Компаратори та сортування без втрати дублікатів критерію
    add_p("3. Зовнішні критерії сортування (Comparator) та збереження записів з однаковим критерієм", font_size=12, bold=True, space_after=Pt(4))
    add_code_text("""public class TitleByYearComparator implements Comparator<Title> {
    @Override
    public int compare(Title first, Title second) {
        return Integer.compare(first.getYear(), second.getYear());
    }
}

public class UserByRegistrationDateComparator implements Comparator<User> {
    @Override
    public int compare(User first, User second) {
        return first.getRegistrationDate().compareTo(second.getRegistrationDate());
    }
}""")
    add_p("Пояснення: Критерії сортування винесені в окремі класи-компаратори (TitleByYearComparator та UserByRegistrationDateComparator) і передаються в getSorted(Comparator). Це дозволяє додавати нові критерії сортування без зміни класів записів і самого сховища. У методі getSorted створюється список ArrayList на основі значень мапи та сортується через List.sort(comparator) замість використання TreeSet. Завдяки цьому записи з однаковим роком виходу (наприклад, 2001 рік для «Шрек» та «Гаррі Поттер») або однаковою датою реєстрації (2021-03-22 для atlas46 та vega13) не губляться — кількість елементів у відсортованому результаті завжди дорівнює кількості записів у сховищі (37).",
          font_size=12, space_after=Pt(8))

    # 4. Завантаження файлів у Main
    add_p("4. Робота в Main: завантаження обох файлів, пошук, сортування та перевірка захисту", font_size=12, bold=True, space_after=Pt(4))
    add_code_text("""RecordStorage<String, Title> titleStorage = new RecordStorage<>();
RecordStorage<String, User> userStorage = new RecordStorage<>();
StorageLoader loader = new StorageLoader();

StorageLoader.LoadSummary titlesSummary = loader.loadFromFile(titlesPath, new TitleParser(), titleStorage);
StorageLoader.LoadSummary usersSummary = loader.loadFromFile(usersPath, new UserParser(), userStorage);""")
    add_p("Пояснення: Обидва файли завантажуються у два екземпляри того самого узагальненого класу RecordStorage за допомогою спільного методу loadFromFile у потоковому режимі (BufferedReader із явним кодуванням UTF-8).",
          font_size=12, space_after=Pt(12))

    # Результати роботи
    add_p("Результати виконання програми для обох файлів варіанта", font_size=13, bold=True, space_after=Pt(4))
    add_code_text("""Тайтли: рядків у файлі 40, записів у сховищі 37 (оновлено дублікатів ключа: 3)
Пошук T-1017: Назад у майбутнє, 1985 (рейтинг 9.2)
Пошук T-2521: Матриця, 1999 (рейтинг 7.7)
Пошук T-0000: не знайдено
За роком виходу (37 записів):
  1985  Назад у майбутнє (фільм, id=T-1017, рейтинг 9.2)
  1999  Матриця (фільм, id=T-2521, рейтинг 7.7)
  2001  Шрек (фільм, id=T-6145, рейтинг 8.1)
  2001  Гаррі Поттер і філософський камінь (фільм, id=T-5768, рейтинг 7.8)
  2005  Аватар: Останній захисник (серіал, id=T-7244, рейтинг 7.5)
  ...
  2023  Людина-павук: Навколо всесвіту (фільм, id=T-5131, рейтинг 8.3)
  2023  Мавка. Лісова пісня (фільм, id=T-3341, рейтинг 7.2)
  2023  Оппенгеймер (фільм, id=T-8369, рейтинг 7.2)
  2023  Довбуш (фільм, id=T-5785, рейтинг 7.2)
  2024  Дюна: Частина друга (фільм, id=T-6389, рейтинг 7.9)

Користувачі: рядків у файлі 40, записів у сховищі 37 (оновлено дублікатів ключа: 3)
Пошук nova36: Ковальчук Олена, 2022-03-25
Пошук rocket79: Мельник Віктор, 2025-06-13
Пошук unknown99: не знайдено
За датою реєстрації (37 записів):
  2021-03-22  Павленко Ірина (логін: atlas46)
  2021-03-22  Руденко Софія (логін: vega13)
  2021-05-25  Тимошенко Олена (логін: coder84)
  ...
  2024-11-17  Поліщук Андрій (логін: echo53)
  2024-11-17  Бондаренко Наталія (логін: orbit13)
  2025-06-13  Мельник Віктор (логін: rocket79)
  2025-09-23  Поліщук Марія (логін: spark63)

Обхід сховища через for-each: переглянуто 37 записів
Спроба змінити getAll() ззовні: відхилено (UnsupportedOperationException)
Спроба видалити запис через iterator.remove(): відхилено (UnsupportedOperationException)
Кількість записів у сховищі після спроб зміни: 37""")

    # Висновок
    add_p("Висновок", font_size=13, bold=True, space_after=Pt(4))
    add_p(
        "Під час виконання лабораторної роботи спроєктовано та реалізовано узагальнене сховище RecordStorage<K, T extends Keyed<K>> на базі LinkedHashMap, яке використовується для типів записів Title та User без приведення типів і без дублювання ключів. "
        "Забезпечено пошук за ключем за O(1), збереження всіх записів із однаковим значенням критерію сортування через сортування списку з зовнішніми Comparator, а також обхід сховища циклом for-each із захистом внутрішнього стану за допомогою незмінних подань Collections.unmodifiableCollection та Collections.unmodifiableList.",
        font_size=12, space_after=Pt(12)
    )

    # Посилання на репозиторій
    add_p("Посилання на репозиторій:", font_size=13, bold=True, space_after=Pt(2))
    add_p("https://github.com/Prokhor1337/java/tree/lab-6", font_size=12, space_after=Pt(6))

    doc.save(output_path)
    print("Report generated successfully at:", output_path)

if __name__ == "__main__":
    create_report("C:/Users/PROsha/Desktop/lab-6/lab6_report.docx")
