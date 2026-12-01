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
    add_p("з практичної роботи № 7\nКПЗ Java", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=Pt(14))
    add_p("Тема 7. Функціональний стиль у Java.\nЛямбда-вирази, Stream API та Optional",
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
    add_p("Практична робота № 7. Функціональний стиль у Java",
          font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=Pt(8))

    add_p("Мета роботи: Набуття практичних навичок запису поведінки лямбда-виразами та посиланнями на методи, обробки колекцій засобами Stream API, а також ознайомлення з лінивістю потоків і роботою з результатом, якого може не бути, через клас Optional.",
          font_size=12, space_after=Pt(8))

    add_p("Завдання за варіантом: Варіант 0 (25 % 5 = 0)", font_size=12, bold=True, space_after=Pt(4))
    add_p("Клас: Title (id, назва, рік). Сортування: за роком. Що обчислити: список назв тайтлів, що вийшли після 2015 року. Пошук без результату: тайтл, що вийшов до 1950 року.",
          font_size=12, space_after=Pt(12))

    # --- ЗАВДАННЯ 1 ---
    add_p("1. Сортування трьома способами та обмеження локальних змінних у лямбді", font_size=13, bold=True, space_after=Pt(6))
    add_code_text("""// Спосіб 1: анонімний клас (6 рядків у блоці виклику)
copy.sort(new Comparator<Title>() {
    @Override
    public int compare(Title a, Title b) {
        return Integer.compare(a.getYear(), b.getYear());
    }
});

// Спосіб 2: лямбда-вираз (1 рядок)
copy.sort((a, b) -> Integer.compare(a.getYear(), b.getYear()));

// Спосіб 3: Comparator.comparingInt з посиланням на метод (1 вираз)
copy.sort(Comparator.comparingInt(Title::getYear));""")

    add_p("Порівняння способів: Усі три способи дають ідентичний порядок елементів (від 1985 до 2024 року). Анонімний клас займає 6 рядків шаблонного коду, лямбда скорочує запис до 1 рядка, а посилання на метод Title::getYear у зв'язці з Comparator.comparingInt робить намір найлаконічнішим і найчитабельнішим.",
          font_size=12, space_after=Pt(6))

    add_p("Спроба змінити локальну змінну int calls = 0 всередині лямбди:", font_size=12, bold=True, space_after=Pt(2))
    add_code_text("""int calls = 0;
titles.sort((a, b) -> {
    calls++;
    return Integer.compare(a.getYear(), b.getYear());
});

Повідомлення компілятора javac:
error: local variables referenced from a lambda expression must be final or effectively final
            calls++;
            ^""")
    add_p("Пояснення: Лямбда-вираз не захоплює саму змінну зі стеку методу, а отримує копію її значення, оскільки лямбда може бути викликана пізніше або навіть в іншому потоці після завершення методу, де локальний стек уже знищено. Якби зміну локальної змінної було дозволено, зміни в копії не впливали б на оригінал і призводили б до гонок даних (race conditions). Тому Java вимагає, щоб локальна змінна була оголошена як final або була фактично незмінною (effectively final).",
          font_size=12, space_after=Pt(10))

    # --- ЗАВДАННЯ 2 ---
    add_p("2. Цикл for-each проти Stream API та лінивість конвеєра (peek)", font_size=13, bold=True, space_after=Pt(6))
    add_code_text("""// Цикл for-each
public List<String> getTitlesAfterYearLoop(List<Title> titles, int minYear) {
    List<String> result = new ArrayList<>();
    for (Title title : titles) {
        if (title.getYear() > minYear) {
            result.add(title.getName());
        }
    }
    return result;
}

// Stream API (одним виразом)
public List<String> getTitlesAfterYearStream(List<Title> titles, int minYear) {
    return titles.stream()
            .filter(t -> t.getYear() > minYear)
            .map(Title::getName)
            .toList();
}""")

    add_p("Перевірка лінивості через peek (без термінальної операції та з нею):", font_size=12, bold=True, space_after=Pt(2))
    add_code_text("""Stream<String> lazyPipeline = titles.stream()
        .filter(t -> t.getYear() > minYear)
        .peek(t -> System.out.println("peek: " + t.getId() + " " + t.getName()))
        .map(Title::getName);

// Запуск 1 (без термінальної операції): метод peek нічого не надрукував.
// Запуск 2 (lazyPipeline.toList()): надруковано рядки:
peek: T-7161 Зоотрополіс
peek: T-6389 Дюна: Частина друга
peek: T-3625 Іграшкова історія 4
peek: T-8507 Дюна""")
    add_p("Пояснення: Результат циклу та Stream API повністю збігається ([Зоотрополіс, Дюна: Частина друга, Іграшкова історія 4, Дюна]). Без термінальної операції проміжні операції (filter, peek, map) лише будують опис конвеєра і не запускають обчислення (ліниве виконання / lazy evaluation). Тільки виклик термінальної операції (наприклад, toList()) запускає протягування елементів по конвеєру.",
          font_size=12, space_after=Pt(10))

    # --- ЗАВДАННЯ 3 ---
    add_p("3. Робота з Optional: get() проти map(...) та orElse(...)", font_size=13, bold=True, space_after=Pt(6))
    add_code_text("""Optional<Title> missingTitle = titles.stream()
        .filter(t -> t.getYear() < 1950)
        .findFirst(); // Optional.empty

Title value = missingTitle.get(); // Викликає виняток!

Виняток при виклику get() на порожньому Optional:
java.util.NoSuchElementException: No value present
	at java.base/java.util.Optional.get(Optional.java:143)
	at app.Main.readWithGet(Main.java:97)
	at app.Main.runTask3(Main.java:78)
	at app.Main.main(Main.java:36)

String missingName = missingTitle.map(Title::getName).orElse("не знайдено"); // "не знайдено"
String foundName = service.findFirstAfterYear(titles, 2015)
        .map(Title::getName)
        .orElse("не знайдено"); // "Зоотрополіс\"""")
    add_p("Пояснення: Метод findFirst() повертає Optional<Title>, оскільки елемент за умовою може бути відсутнім. Прямий виклик get() на порожньому Optional без попередньої перевірки завершується винятком NoSuchElementException (що фактично небезпечніше, ніж ручна перевірка на null). Натомість комбінація map(...).orElse(\"не знайдено\") безпечно перетворює значення, якщо воно є, або повертає резервне значення за замовчуванням без ризику винятку.",
          font_size=12, space_after=Pt(12))

    # --- ВИВІД ПРОГРАМИ ---
    add_p("Вивід програми", font_size=13, bold=True, space_after=Pt(4))
    add_code_text("""Завдання 1. Сортування списку трьома способами
1) Анонімний клас: [T-1017 Назад у майбутнє (1985), T-2521 Матриця (1999), T-6145 Шрек (2001), T-1270 Час пригод (2010), T-2951 Головоломка (2015), T-7161 Зоотрополіс (2016), T-3625 Іграшкова історія 4 (2019), T-8507 Дюна (2021), T-6389 Дюна: Частина друга (2024)]
2) Лямбда-вираз: [T-1017 Назад у майбутнє (1985), T-2521 Матриця (1999), T-6145 Шрек (2001), T-1270 Час пригод (2010), T-2951 Головоломка (2015), T-7161 Зоотрополіс (2016), T-3625 Іграшкова історія 4 (2019), T-8507 Дюна (2021), T-6389 Дюна: Частина друга (2024)]
3) Comparator.comparingInt: [T-1017 Назад у майбутнє (1985), T-2521 Матриця (1999), T-6145 Шрек (2001), T-1270 Час пригод (2010), T-2951 Головоломка (2015), T-7161 Зоотрополіс (2016), T-3625 Іграшкова історія 4 (2019), T-8507 Дюна (2021), T-6389 Дюна: Частина друга (2024)]

Завдання 2. Цикл for-each проти Stream API та лінивість peek
Цикл (рік > 2015): [Зоотрополіс, Дюна: Частина друга, Іграшкова історія 4, Дюна]
Потік (рік > 2015): [Зоотрополіс, Дюна: Частина друга, Іграшкова історія 4, Дюна]
Результати збігаються: true

Запуск конвеєра з peek БЕЗ термінальної операції:
Об'єкт Stream створено (чи виконався peek вище?): true

Запуск конвеєра з peek ТА термінальною операцією toList():
peek: T-7161 Зоотрополіс
peek: T-6389 Дюна: Частина друга
peek: T-3625 Іграшкова історія 4
peek: T-8507 Дюна
Результат після термінальної операції: [Зоотрополіс, Дюна: Частина друга, Іграшкова історія 4, Дюна]

Завдання 3. Пошук через Optional (get проти orElse)
Результат пошуку до 1950 року: Optional.empty
Виняток при виклику get() на порожньому Optional:
java.util.NoSuchElementException: No value present
	at java.base/java.util.Optional.get(Optional.java:143)
	at app.Main.readWithGet(Main.java:97)
	at app.Main.runTask3(Main.java:78)
	at app.Main.main(Main.java:36)
Пошук без результату (map + orElse): не знайдено
Пошук за умовою досліду 2 (рік > 2015, map + orElse): Зоотрополіс""")

    # --- ВИСНОВОК ---
    add_p("Висновок", font_size=13, bold=True, space_after=Pt(4))
    add_p(
        "Під час виконання практичної роботи досліджено сортування списку об'єктів Title анонімним класом, лямбда-виразом і посиланням на метод, а також перевірено вимогу final або effectively final для локальних змінних у лямбді. "
        "Порівняно обробку колекції в циклі for-each і через Stream API та підтверджено лінивість проміжних операцій на прикладі peek без термінальної операції і з toList(). "
        "Зафіксовано виняток NoSuchElementException при виклику get() на порожньому Optional та виконано обробку знайденого й відсутнього значень через map(...) та orElse(...).",
        font_size=12, space_after=Pt(12)
    )

    # --- РЕПОЗИТОРІЙ ---
    add_p("Посилання на репозиторій:", font_size=13, bold=True, space_after=Pt(2))
    add_p("https://github.com/Prokhor1337/java/tree/pract-7", font_size=12, space_after=Pt(6))

    doc.save(output_path)
    print("Report generated successfully at:", output_path)

if __name__ == "__main__":
    create_report("C:/Users/PROsha/Desktop/pract-7/pract7_report.docx")
