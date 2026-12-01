import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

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

    def add_code_block(code_text):
        table = doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        cell = table.cell(0, 0)
        cell.width = Inches(6.5)
        set_cell_background(cell, "1E1E1E")

        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = OxmlElement('w:tcMar')
        for margin in ['top', 'bottom']:
            m = OxmlElement(f'w:{margin}')
            m.set(qn('w:w'), '120')
            m.set(qn('w:type'), 'dxa')
            tcMar.append(m)
        for margin in ['left', 'right']:
            m = OxmlElement(f'w:{margin}')
            m.set(qn('w:w'), '180')
            m.set(qn('w:type'), 'dxa')
            tcMar.append(m)
        tcPr.append(tcMar)

        p = cell.paragraphs[0]
        p.paragraph_format.line_spacing = 1.05
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(code_text.strip())
        run.font.name = "Consolas"
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(220, 220, 220)

        p_after = doc.add_paragraph()
        p_after.paragraph_format.space_after = Pt(4)

    # Титульна сторінка
    add_p("Державний університет інформаційно-комунікаційних технологій\nКафедра технологій цифрового розвитку",
          font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=Pt(36))

    for _ in range(3):
        add_p("", space_after=Pt(10))

    add_p("З В І Т", font_size=18, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=Pt(12))
    add_p("з лабораторної роботи № 5\nКПЗ Java", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=Pt(14))
    add_p("Тема 5. Винятки, захисне програмування та основи вводу-виводу.\nУтиліта імпорту даних з текстового файлу",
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
    add_p("Лабораторна робота № 5. Утиліта імпорту даних з текстового файлу",
          font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=Pt(8))

    add_p("Мета роботи: Формування навичок захисного програмування та обробки помилок у застосунку, що працює з зовнішніми даними: перевірки даних на межі, створення й перехоплення власних винятків, гарантованого закриття ресурсів і потокового читання файлів з явно заданим кодуванням.",
          font_size=12, space_after=Pt(8))

    add_p("Завдання за варіантом: Варіант 0 (25)", font_size=12, bold=True, space_after=Pt(4))
    add_p("Формат рядка: ПІБ;предмет;оцінка. Правила коректності: ціла оцінка від 0 до 100, ПІБ не порожнє. Підсумок у звіті: кількість записів, середній, мінімальний і максимальний бал.",
          font_size=12, space_after=Pt(12))

    add_p("Ключові фрагменти коду та пояснення архітектурних рішень", font_size=13, bold=True, space_after=Pt(8))

    # 1. Власні винятки та модель предметної області
    add_p("1. Власні винятки та захист доменної моделі (StudentGrade)", font_size=12, bold=True, space_after=Pt(4))
    add_code_block("""package exception;

public class InvalidRecordException extends Exception {
    public InvalidRecordException(String message) {
        super(message);
    }

    public InvalidRecordException(String message, Throwable cause) {
        super(message, cause);
    }
}""")
    add_code_block("""package model;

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
}""")
    add_p("Пояснення: Створено два перевірювані винятки: InvalidRecordException (для некоректних рядків даних) та ImportFileException (для помилок читання/запису файлів). Обидва конструктори підтримують параметр Throwable cause, що зберігає першопричину з нижнього рівня. У конструкторі класу StudentGrade перевіряються всі інваріанти домену (непорожнє ПІБ, предмет та діапазон оцінки 0..100), тому об'єкт предметної області неможливо створити з некоректними даними.",
          font_size=12, space_after=Pt(8))

    # 2. Перевірка даних на межі
    add_p("2. Перевірка даних на межі під час розбору рядка (GradeRecordParser)", font_size=12, bold=True, space_after=Pt(4))
    add_code_block("""public StudentGrade parse(String rawLine) throws InvalidRecordException {
    if (rawLine == null || rawLine.isBlank()) {
        throw new InvalidRecordException("порожній рядок");
    }

    String[] parts = rawLine.split(";", -1);
    if (parts.length != 3) {
        throw new InvalidRecordException("очікувалось 3 поля, отримано " + parts.length);
    }

    String studentName = parts[0].strip();
    String subject = parts[1].strip();
    String rawGrade = parts[2].strip();

    if (rawGrade.isEmpty()) {
        throw new InvalidRecordException("оцінка не може бути порожньою");
    }

    int grade;
    try {
        grade = Integer.parseInt(rawGrade);
    } catch (NumberFormatException e) {
        throw new InvalidRecordException("\\"" + rawGrade + "\\" не є цілим числом", e);
    }

    return new StudentGrade(studentName, subject, grade);
}""")
    add_p("Пояснення: Зовнішній рядок перевіряється одразу на вході в утиліту: контролюється порожність рядка, точна кількість полів через split(\";\", -1) та коректність перетворення оцінки в ціле число. Помилка NumberFormatException перехоплюється та перекидається в InvalidRecordException зі збереженням причини e, завдяки чому не губиться інформація про те, що саме не вдалося розпізнати на нижньому рівні.",
          font_size=12, space_after=Pt(8))

    # 3. Потокова обробка, try-with-resources, кодування
    add_p("3. Потокове читання великих файлів, закриття ресурсів та кодування (GradeImporter)", font_size=12, bold=True, space_after=Pt(4))
    add_code_block("""try (BufferedReader reader = new BufferedReader(
        new InputStreamReader(new FileInputStream(inputPath.toFile()), StandardCharsets.UTF_8))) {

    String header = reader.readLine();
    if (header == null) {
        throw new ImportFileException("файл " + inputPath + " порожній");
    }

    String line;
    int lineNumber = 1;
    while ((line = reader.readLine()) != null) {
        lineNumber++;
        try {
            StudentGrade record = parser.parse(line);
            int grade = record.getGrade();
            importedCount++;
            gradeSum += grade;
            if (grade < minGrade) minGrade = grade;
            if (grade > maxGrade) maxGrade = grade;
        } catch (InvalidRecordException e) {
            rejectedCount++;
            System.out.println("Рядок " + lineNumber + ": " + formatExceptionDetail(e));
        }
    }
} catch (FileNotFoundException e) {
    throw new ImportFileException("файл " + inputPath + " не знайдено", e);
} catch (IOException e) {
    throw new ImportFileException("помилка читання файлу " + inputPath, e);
}""")
    add_p("Пояснення: Файл читається потоково рядок за рядком за допомогою BufferedReader без завантаження всього файлу у список чи масив у пам'яті (складність за пам'яттю O(1)), що дозволяє без затримок обробити великий файл v0_large.txt на 200 тисяч рядків. Конструкція try-with-resources гарантує закриття вхідного та вихідного потоків навіть за аварійного завершення, а кодування StandardCharsets.UTF_8 вказано явно для обох операцій. Пошкоджений рядок перехоплюється всередині циклу (InvalidRecordException), виводиться його номер і причина, після чого імпорт продовжується далі.",
          font_size=12, space_after=Pt(8))

    # 4. Перехоплення в Main та повідомлення користувачеві
    add_p("4. Обробка помилок на рівні CLI та повідомлення для користувача (Main)", font_size=12, bold=True, space_after=Pt(4))
    add_code_block("""GradeImporter importer = new GradeImporter(new GradeRecordParser());
try {
    Path inputPath = Path.of(args[0]);
    Path outputPath = Path.of(args[1]);

    ImportResult result = importer.importFile(inputPath, outputPath);
    System.out.println("Імпортовано: " + result.importedCount()
            + ", відхилено: " + result.rejectedCount()
            + ". Звіт записано у " + outputPath);
} catch (ImportFileException e) {
    String causeDetail = e.getCause() != null
            ? " (" + e.getCause().getClass().getSimpleName() + ": " + e.getCause().getMessage() + ")"
            : "";
    System.out.println("Помилка: " + e.getMessage() + causeDetail);
}""")
    add_p("Пояснення: Критичні помилки файлової системи (відсутній файл чи неможливість запису) перехоплюються у верхній точці входу Main. Користувач отримує зрозуміле повідомлення українською мовою із зазначенням причини нижнього рівня, без виведення технічного стектрейсу.",
          font_size=12, space_after=Pt(12))

    # Результати роботи на всіх файлах
    add_p("Результати запуску утиліти", font_size=13, bold=True, space_after=Pt(6))

    add_p("1. Запуск на коректному файлі (v0_correct.txt):", font_size=12, bold=True, space_after=Pt(2))
    add_code_block("""java -jar target/importer.jar v0_correct.txt report_correct.txt
Імпортовано: 20, відхилено: 0. Звіт записано у report_correct.txt

Вміст файлу report_correct.txt:
Підсумковий звіт імпорту оцінок студентів
Кількість імпортованих записів: 20
Кількість відхилених записів: 0
Середній бал: 47.30
Мінімальний бал: 2
Максимальний бал: 97""")

    add_p("2. Запуск на пошкодженому файлі (v0_damaged.txt):", font_size=12, bold=True, space_after=Pt(2))
    add_code_block("""java -jar target/importer.jar v0_damaged.txt report_damaged.txt
Рядок 4: оцінка 105 поза межами 0..100
Рядок 7: очікувалось 3 поля, отримано 2
Рядок 10: "дев'ять" не є цілим числом (NumberFormatException: For input string: "дев'ять")
Рядок 13: ПІБ не може бути порожнім
Рядок 16: порожній рядок
Рядок 19: оцінка -3 поза межами 0..100
Рядок 22: очікувалось 3 поля, отримано 4
Рядок 25: "8.5" не є цілим числом (NumberFormatException: For input string: "8.5")
Імпортовано: 17, відхилено: 8. Звіт записано у report_damaged.txt

Вміст файлу report_damaged.txt:
Підсумковий звіт імпорту оцінок студентів
Кількість імпортованих записів: 17
Кількість відхилених записів: 8
Середній бал: 52.59
Мінімальний бал: 0
Максимальний бал: 98""")

    add_p("3. Запуск на великому файлі (v0_large.txt, ~10.75 МБ, 200 000 записів):", font_size=12, bold=True, space_after=Pt(2))
    add_code_block("""java -jar target/importer.jar v0_large.txt report_large.txt
Рядок 6580: очікувалось 3 поля, отримано 4
Рядок 7405: очікувалось 3 поля, отримано 4
... (виведено всі 106 пошкоджених рядків із номером і причиною) ...
Рядок 196588: оцінка 105 поза межами 0..100
Рядок 199825: оцінка -3 поза межами 0..100
Імпортовано: 199894, відхилено: 106. Звіт записано у report_large.txt

Вміст файлу report_large.txt:
Підсумковий звіт імпорту оцінок студентів
Кількість імпортованих записів: 199894
Кількість відхилених записів: 106
Середній бал: 49.95
Мінімальний бал: 0
Максимальний бал: 100""")

    add_p("4. Запуск на неіснуючому файлі та за неможливості запису:", font_size=12, bold=True, space_after=Pt(2))
    add_code_block("""java -jar target/importer.jar nofile.txt report_nofile.txt
Помилка: файл nofile.txt не знайдено (FileNotFoundException: nofile.txt (The system cannot find the file specified))

java -jar target/importer.jar v0_correct.txt nonexistent_dir/report.txt
Помилка: не вдалося записати звіт у файл nonexistent_dir\\report.txt (FileNotFoundException: nonexistent_dir\\report.txt (The system cannot find the path specified))""")

    # Висновок
    add_p("Висновок", font_size=13, bold=True, space_after=Pt(4))
    add_p(
        "Під час виконання лабораторної роботи було розроблено стійку до помилок консольну утиліту імпорту оцінок студентів із текстових файлів. "
        "Застосовано підхід захисного програмування: перевірку даних реалізовано на межі під час розбору рядка та в конструкторі доменної моделі StudentGrade, що виключає створення об'єктів із некоректним станом. "
        "Власні винятки InvalidRecordException та ImportFileException забезпечують збереження першопричини збою без показу стектрейсу користувачеві. "
        "Використання try-with-resources із явним кодуванням UTF-8 та потокового читання BufferedReader дозволило безпечно й швидко обробити великий файл на майже 200 тисяч рядків без завантаження його в пам'ять цілком.",
        font_size=12, space_after=Pt(12)
    )

    # Посилання на репозиторій
    add_p("Посилання на репозиторій:", font_size=13, bold=True, space_after=Pt(2))
    add_p("https://github.com/Prokhor1337/java/tree/lab-5", font_size=12, space_after=Pt(6))

    doc.save(output_path)
    print("Report generated successfully at:", output_path)

if __name__ == "__main__":
    create_report("C:/Users/PROsha/Desktop/lab-5/lab5_report.docx")
