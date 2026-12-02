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
    add_p("з лабораторної роботи № 7\nКПЗ Java", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=Pt(14))
    add_p("Тема 7. Функціональний стиль у Java.\nЗвіт за набором даних засобами Stream API",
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
    add_p("Лабораторна робота № 7. Звіт за набором даних засобами Stream API",
          font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=Pt(8))

    add_p("Мета роботи: Формування навичок обробки даних засобами Stream API: перетворення рядків файлу на об'єкти, групування з підсумками, впорядкування, пошуку за ключем і коректної роботи з повторюваними та відсутніми даними.",
          font_size=12, space_after=Pt(8))

    add_p("Завдання за варіантом: Варіант 0 (25)", font_size=12, bold=True, space_after=Pt(4))
    add_p("Сервіс: стрімінг (titles). Формат рядка: id;назва;жанр;рік;рейтинг. Підсумок у категорії: середній рейтинг у жанрі. Показник для топ-5: рейтинг.",
          font_size=12, space_after=Pt(12))

    add_p("Ключові фрагменти коду та пояснення рішень", font_size=13, bold=True, space_after=Pt(8))

    # 1. Модель Title та перетворення рядків у об'єкти
    add_p("1. Перетворення рядків у об'єкти Title та усунення повторів (Title.java, TitleAnalyticsService.java)", font_size=12, bold=True, space_after=Pt(4))
    add_code_text("""@Override
public boolean equals(Object o) {
    if (this == o) {
        return true;
    }
    if (!(o instanceof Title that)) {
        return false;
    }
    return Objects.equals(id, that.id);
}

@Override
public int hashCode() {
    return Objects.hash(id);
}""")
    add_code_text("""public List<Title> loadAllTitles(Path filePath) throws DataLoadException {
    try (Stream<String> lines = Files.lines(filePath, StandardCharsets.UTF_8)) {
        return lines
                .skip(1)
                .filter(line -> !line.isBlank())
                .map(parser::parse)
                .toList();
    } catch (NoSuchFileException e) {
        throw new DataLoadException("файл " + filePath + " не знайдено", e);
    } catch (IOException e) {
        throw new DataLoadException("помилка читання файлу " + filePath, e);
    } catch (InvalidRecordException e) {
        throw new DataLoadException("помилка формату запису: " + e.getMessage(), e);
    }
}

public List<Title> deduplicate(List<Title> titles) {
    return titles.stream()
            .distinct()
            .toList();
}""")
    add_p("Пояснення: Усі рядки файлу v0_titles.txt (окрім заголовка через skip(1)) перетворюються на об'єкти класу Title за допомогою TitleParser::parse у потоці Files.lines із явним кодуванням UTF-8. У класі Title перевизначено equals та hashCode за ключем id, тому виклик distinct() у методі deduplicate залишає рівно 36 унікальних записів із 40 рядків без зміни зовнішніх змінних усередині лямбда-виразів.",
          font_size=12, space_after=Pt(8))

    # 2. Підсумки за жанрами
    add_p("2. Підсумки за категоріями (жанрами) за алфавітом (TitleAnalyticsService.java)", font_size=12, bold=True, space_after=Pt(4))
    add_code_text("""public Map<String, DoubleSummaryStatistics> summarizeByGenre(List<Title> titles) {
    return titles.stream()
            .collect(Collectors.groupingBy(
                    Title::getGenre,
                    TreeMap::new,
                    Collectors.summarizingDouble(Title::getRating)
            ));
}""")
    add_p("Пояснення: Колектор Collectors.groupingBy групує вже дедупліковані об'єкти Title за жанром (Title::getGenre). Передача фабрики TreeMap::new автоматично впорядковує жанри за алфавітом (анімація, детектив, драма, супергерої, фантастика, фентезі), а вкладений колектор Collectors.summarizingDouble(Title::getRating) за один прохід обчислює і кількість записів у жанрі (getCount), і середній рейтинг (getAverage).",
          font_size=12, space_after=Pt(8))

    # 3. Топ-5 за рейтингом
    add_p("3. П'ять записів із найбільшим рейтингом (TitleAnalyticsService.java)", font_size=12, bold=True, space_after=Pt(4))
    add_code_text("""public List<Title> getTop5ByRating(List<Title> titles) {
    return titles.stream()
            .sorted(Comparator.comparingDouble(Title::getRating)
                    .reversed()
                    .thenComparing(Title::getId))
            .limit(5)
            .toList();
}""")
    add_p("Пояснення: Записи впорядковуються за спаданням рейтингу через Comparator.comparingDouble(Title::getRating).reversed(). Для однакових значень рейтингу додано вторинний критерій .thenComparing(Title::getId), що забезпечує детермінований порядок за ключем (наприклад, T-1469 Локі перед T-8427 Тор: Рагнарок за рейтингу 9.3, та T-3046 Аркейн перед T-3927 Як приборкати дракона за рейтингу 9.2). Операція limit(5) відбирає перші п'ять записів.",
          font_size=12, space_after=Pt(8))

    # 4. Пошук за ключем та обробка відсутнього ключа
    add_p("4. Пошук за ключем через Optional (TitleAnalyticsService.java, Main.java)", font_size=12, bold=True, space_after=Pt(4))
    add_code_text("""public Optional<Title> findById(List<Title> titles, String id) {
    return titles.stream()
            .filter(title -> title.getId().equals(id))
            .findFirst();
}""")
    add_code_text("""String searchResult = service.findById(uniqueTitles, searchKey)
        .map(Title::toString)
        .orElse("не знайдено");
System.out.println("Пошук " + searchKey + ": " + searchResult);""")
    add_p("Пояснення: Метод findById повертає Optional<Title>, що усуває повернення null. У Main результат перетворюється через .map(Title::toString) для знайденого запису або замінюється на рядок \"не знайдено\" через .orElse(\"не знайдено\") для відсутнього ключа без виникнення винятку.",
          font_size=12, space_after=Pt(12))

    # Результати обох запусків
    add_p("Результати обох запусків програми", font_size=13, bold=True, space_after=Pt(6))

    add_p("1. Запуск із ключем, що є у файлі (T-1651):", font_size=12, bold=True, space_after=Pt(2))
    add_code_text("""java -jar target/report.jar v0_titles.txt T-1651
Рядків у файлі: 40, унікальних записів: 36
Жанри (кількість, середній рейтинг):
  анімація     14  8.22
  детектив      1  8.20
  драма         2  8.30
  супергерої    6  8.07
  фантастика   10  8.04
  фентезі       3  7.10
Топ-5 за рейтингом:
  9.3  T-1469  Локі
  9.3  T-8427  Тор: Рагнарок
  9.2  T-3046  Аркейн
  9.2  T-3927  Як приборкати дракона
  9.1  T-2771  Довбуш
Пошук T-1651: Інтерстеллар (2014), рейтинг 7.5""")

    add_p("2. Запуск із ключем, якого немає у файлі (T-0000):", font_size=12, bold=True, space_after=Pt(2))
    add_code_text("""java -jar target/report.jar v0_titles.txt T-0000
Рядків у файлі: 40, унікальних записів: 36
Жанри (кількість, середній рейтинг):
  анімація     14  8.22
  детектив      1  8.20
  драма         2  8.30
  супергерої    6  8.07
  фантастика   10  8.04
  фентезі       3  7.10
Топ-5 за рейтингом:
  9.3  T-1469  Локі
  9.3  T-8427  Тор: Рагнарок
  9.2  T-3046  Аркейн
  9.2  T-3927  Як приборкати дракона
  9.1  T-2771  Довбуш
Пошук T-0000: не знайдено""")

    # Висновок
    add_p("Висновок", font_size=13, bold=True, space_after=Pt(4))
    add_p(
        "Під час виконання лабораторної роботи реалізовано консольну програму формування звіту за файлом v0_titles.txt засобами Stream API без зміни зовнішніх змінних усередині лямбда-виразів. "
        "Рядки файлу перетворено на об'єкти Title, усунуто 4 повторювані записи через distinct() на основі equals і hashCode за полем id, виконано групування за жанрами у TreeMap із підрахунком кількості й середнього рейтингу, визначено топ-5 за рейтингом і ключем та реалізовано пошук за ключем через Optional.",
        font_size=12, space_after=Pt(12)
    )

    # Посилання на репозиторій
    add_p("Посилання на репозиторій:", font_size=13, bold=True, space_after=Pt(2))
    add_p("https://github.com/Prokhor1337/java/tree/lab-7", font_size=12, space_after=Pt(6))

    doc.save(output_path)
    print("Report generated successfully at:", output_path)

if __name__ == "__main__":
    create_report("C:/Users/PROsha/Desktop/lab-7/lab7_report.docx")
