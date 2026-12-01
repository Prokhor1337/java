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

def set_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for b_name in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']:
        b = OxmlElement(f'w:{b_name}')
        b.set(qn('w:val'), 'single')
        b.set(qn('w:sz'), '4')
        b.set(qn('w:space'), '0')
        b.set(qn('w:color'), '444444')
        borders.append(b)
    tblPr.append(borders)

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
    add_p("з практичної роботи № 6\nКПЗ Java", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=Pt(14))
    add_p("Тема 6. Узагальнення (Generics) та Collections Framework.\nУзагальнені типи, вибір колекції та рівність об'єктів",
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
    add_p("Практична робота № 6. Узагальнення (Generics) та Collections Framework",
          font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=Pt(8))

    add_p("Мета роботи: Набуття практичних навичок використання узагальнених класів і методів, ознайомлення з поведінкою основних реалізацій Collections Framework на великій кількості елементів, а також з контрактами методів equals і hashCode та їхнім впливом на роботу хеш-колекцій.",
          font_size=12, space_after=Pt(8))

    add_p("Завдання за варіантом: Варіант 0 (25 % 5 = 0)", font_size=12, bold=True, space_after=Pt(4))
    add_p("Клас: тайтл стрімінгового сервісу (Title). Поля: id, назва (name), рік (year). Ключ рівності: id.",
          font_size=12, space_after=Pt(12))

    # --- ЗАВДАННЯ 1 ---
    add_p("1. Узагальнені типи (Generics), версія на Object та wildcards", font_size=13, bold=True, space_after=Pt(6))

    add_p("1.1. Узагальнений контейнер Box<T>, версія ObjectBox та узагальнений метод:", font_size=12, bold=True, space_after=Pt(2))
    add_code_block("""public class Box<T> {
    private T item;
    public void put(T item) { this.item = item; }
    public T get() { return item; }
}

public class ObjectBox {
    private Object item;
    public void put(Object item) { this.item = item; }
    public Object get() { return item; }
}

public static <T> void printListInfo(String label, List<T> items) {
    T first = items.get(0);
    System.out.println(label + ": розмір = " + items.size() + ", перший елемент = " + first);
}""")

    add_p("Спроба покласти значення типу String у контейнер Box<Title> викликає помилку компіляції:", font_size=12, space_after=Pt(2))
    add_code_block("""Box<Title> box = new Box<>();
box.put("abc");

Реакція компілятора javac:
error: incompatible types: String cannot be converted to Title
        box.put("abc");
                ^""")

    add_p("У версії ObjectBox та сама операція успішно компілюється, але призводить до помилки під час виконання (ClassCastException):", font_size=12, space_after=Pt(2))
    add_code_block("""ObjectBox objBox = new ObjectBox();
objBox.put("abc");
Title wrongCast = (Title) objBox.get();

Стектрейс:
java.lang.ClassCastException: class java.lang.String cannot be cast to class model.Title
	at app.Main.readTitleFromObjectBox(Main.java:74)
	at app.Main.runTask1(Main.java:56)
	at app.Main.main(Main.java:31)""")
    add_p("Пояснення: Узагальнення забезпечують типобезпеку на етапі компіляції (compile-time). У версії на Object тип перевіряється лише під час приведення типу в процесі виконання програми (runtime).", font_size=12, space_after=Pt(6))

    add_p("1.2. Інваріантність Generics (List<Integer> vs List<Number>) та wildcard:", font_size=12, bold=True, space_after=Pt(2))
    add_code_block("""static double total(List<Number> numbers) { ... }
List<Integer> ints = List.of(10, 20, 30);
total(ints);

Реакція компілятора javac:
error: incompatible types: List<Integer> cannot be converted to List<Number>
        total(ints);
              ^

Виправлений варіант із wildcard (? extends Number):
public static double sumNumbers(List<? extends Number> numbers) {
    double sum = 0.0;
    for (Number n : numbers) {
        sum += n.doubleValue();
    }
    return sum;
}""")
    add_p("Пояснення: У Java узагальнені типи інваріантні — хоча Integer є підкласом Number, List<Integer> не є підкласом List<Number>. Якщо б таке перетворення дозволялось, у List<Integer> можна було б додати Double через посилання List<Number>. Конструкція List<? extends Number> робить параметр коваріантним для читання, дозволяючи передавати як List<Integer>, так і List<Double>.", font_size=12, space_after=Pt(10))

    # --- ЗАВДАННЯ 2 ---
    add_p("2. Швидкодія ArrayList, LinkedList і HashSet та видалення під час обходу", font_size=13, bold=True, space_after=Pt(6))

    add_p("2.1. Таблиця виміряного часу (100 000 елементів, 1 000 операцій, 3 прогони):", font_size=12, bold=True, space_after=Pt(4))

    table = doc.add_table(rows=4, cols=6)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table)

    headers = [
        "Прогін",
        "ArrayList\ninsert x1000",
        "LinkedList\ninsert x1000",
        "ArrayList\ncontains x1000",
        "LinkedList\ncontains x1000",
        "HashSet\ncontains x1000"
    ]
    rows_data = [
        ["Прогін 1", "5.95 мс", "84.02 мс", "72.60 мс", "157.92 мс", "0.11 мс"],
        ["Прогін 2", "1.98 мс", "83.81 мс", "57.18 мс", "133.64 мс", "0.07 мс"],
        ["Прогін 3", "1.96 мс", "84.76 мс", "64.84 мс", "135.37 мс", "0.04 мс"],
    ]

    for col_idx, h_text in enumerate(headers):
        cell = table.cell(0, col_idx)
        set_cell_background(cell, "E8E8E8")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)
        r.bold = True

    for row_idx, r_data in enumerate(rows_data, start=1):
        for col_idx, val in enumerate(r_data):
            cell = table.cell(row_idx, col_idx)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)

    add_p("", space_after=Pt(4))
    add_p("Пояснення результатів: Вставка в середину LinkedList за індексом виявилась значно повільнішою (~84 мс проти ~2 мс у ArrayList), оскільки LinkedList мусить лінійно пройти ~50 000 вузлів по вказівниках (cache misses), щоб знайти потрібну позицію, тоді як ArrayList має миттєвий доступ за індексом O(1) і зсуває елементи швидкою системною операцією System.arraycopy. При перевірці contains HashSet працює за константний час O(1) (~0.04–0.11 мс) завдяки хеш-таблиці, тоді як обидва списки виконують повний лінійний перебір O(n).",
          font_size=12, space_after=Pt(6))

    add_p("2.2. Видалення з ArrayList у циклі for-each та через Iterator:", font_size=12, bold=True, space_after=Pt(2))
    add_code_block("""for (Title t : titles) {
    if (t.getYear() < 2015) {
        titles.remove(t);
    }
}

Стектрейс:
java.util.ConcurrentModificationException
	at java.base/java.util.ArrayList$Itr.checkForComodification(ArrayList.java:1095)
	at java.base/java.util.ArrayList$Itr.next(ArrayList.java:1049)
	at app.Main.removeOldTitlesInForEach(Main.java:168)""")

    add_code_block("""Iterator<Title> iterator = titlesIterator.iterator();
while (iterator.hasNext()) {
    Title current = iterator.next();
    if (current.getYear() < 2015) {
        iterator.remove();
    }
}""")
    add_p("Пояснення: Цикл for-each усередині використовує прихований ітератор. Прямий виклик list.remove() змінює лічильник модифікацій списку modCount без відома ітератора, через що на наступній ітерації виникає ConcurrentModificationException. Метод iterator.remove() коректно синхронізує внутрішній лічильник і курсор ітератора, тому видалення виконується без помилок.",
          font_size=12, space_after=Pt(10))

    # --- ЗАВДАННЯ 3 ---
    add_p("3. Поведінка HashSet, контракти equals і hashCode та зміна ключа", font_size=13, bold=True, space_after=Pt(6))
    add_code_block("""@Override
public boolean equals(Object o) {
    if (this == o) return true;
    if (!(o instanceof Title that)) return false;
    return id == that.id;
}

@Override
public int hashCode() {
    return Objects.hash(id);
}""")

    add_code_block("""Set<Title> setBoth = new HashSet<>();
Title first = new Title(1, "Тіні забутих предків", 1965);
Title second = new Title(1, "Дублікат за id", 2020);
setBoth.add(first);
setBoth.add(second);
boolean containsThird = setBoth.contains(new Title(1, "Інша назва", 2024));

first.setId(99); // зміна ключа об'єкта у множині""")

    add_p("Спостереження за трьома станами класу та мутацією ключа:", font_size=12, bold=True, space_after=Pt(2))
    add_code_block("""1) Без equals і hashCode: size = 2, contains = false
2) Лише equals без hashCode: size = 2, contains = false
3) Перевизначено equals і hashCode: size = 1, contains = true
4) Після зміни id об'єкта у HashSet (1 -> 99): size = 1, contains(first) = false, contains(new Title(99)) = false, contains(new Title(1)) = false""")

    add_p("Пояснення:\n"
          "1) Без equals і hashCode використовуються реалізації класу Object, які порівнюють лише адреси об'єктів у пам'яті. Два різних об'єкти з однаковим id вважаються різними (size = 2), а третій не знаходиться (contains = false).\n"
          "2) Якщо перевизначено лише equals, кожен об'єкт отримує інший системний hashCode. HashSet кладе і шукає об'єкти в різних бакетах (кошиках), тому метод equals навіть не викликається (size = 2, contains = false).\n"
          "3) За перевизначення обох методів однакові id дають однаковий хеш-код (один бакет), після чого equals підтверджує рівність: дублікат відхиляється (size = 1), пошук третього об'єкта повертає true.\n"
          "4) Після зміни поля id (1 -> 99) об'єкт фізично залишається лежати в бакеті, що відповідає старому хешу для id = 1. При виклику contains(first) або contains(new Title(99)) шукається бакет для id = 99, де об'єкта немає; а при пошуку за id = 1 у старому бакеті equals порівнює 1 та 99 і повертає false. Об'єкт фактично втрачається для пошуку в HashSet.",
          font_size=12, space_after=Pt(12))

    # --- ВИВІД ПРОГРАМИ ---
    add_p("Повний вивід програми", font_size=13, bold=True, space_after=Pt(4))
    add_code_block("""Практична робота № 6. Варіант 0: Тайтл стрімінгового сервісу (Title)

Завдання 1. Узагальнені типи (Generics) та версія на Object
З контейнера Box<Title> отримано: Тіні забутих предків (id=1, рік=1965)
Узагальнений метод для List<Title>: розмір = 2, перший елемент = Title{id=1, name='Тіні забутих предків', year=1965}
Узагальнений метод для List<String>: розмір = 2, перший елемент = Драма
Помилка виконання у версії ObjectBox:
java.lang.ClassCastException: class java.lang.String cannot be cast to class model.Title (java.lang.String is in module java.base of loader 'bootstrap'; model.Title is in unnamed module of loader 'app')
	at app.Main.readTitleFromObjectBox(Main.java:74)
	at app.Main.runTask1(Main.java:56)
	at app.Main.main(Main.java:31)
Сума List<Integer> через List<? extends Number>: 60.00
Сума List<Double> через List<? extends Number>: 7.00

Завдання 2. Порівняння швидкодії колекцій та видалення під час обходу
Прогін 1: ArrayList insert x1000 = 5.95 мс, LinkedList insert x1000 = 84.02 мс | contains x1000: ArrayList = 72.60 мс, LinkedList = 157.92 мс, HashSet = 0.11 мс
Прогін 2: ArrayList insert x1000 = 1.98 мс, LinkedList insert x1000 = 83.81 мс | contains x1000: ArrayList = 57.18 мс, LinkedList = 133.64 мс, HashSet = 0.07 мс
Прогін 3: ArrayList insert x1000 = 1.96 мс, LinkedList insert x1000 = 84.76 мс | contains x1000: ArrayList = 64.84 мс, LinkedList = 135.37 мс, HashSet = 0.04 мс
Успішно виконано перевірок пошуку (знайдено збігів): 9000

Видалення елементів (рік < 2015) у циклі for-each:
java.util.ConcurrentModificationException
	at java.base/java.util.ArrayList$Itr.checkForComodification(ArrayList.java:1095)
	at java.base/java.util.ArrayList$Itr.next(ArrayList.java:1049)
	at app.Main.removeOldTitlesInForEach(Main.java:168)
	at app.Main.runTask2(Main.java:115)
	at app.Main.main(Main.java:32)

Видалення елементів (рік < 2015) через Iterator:
Залишилось у списку після Iterator: [Title{id=3, name='Додому', year=2019}, Title{id=4, name='Памфір', year=2022}]

Завдання 3. Поведінка HashSet та контракти equals і hashCode
1) Без equals і hashCode: size = 2, contains = false
2) Лише equals без hashCode: size = 2, contains = false
3) Перевизначено equals і hashCode: size = 1, contains = true
4) Після зміни id об'єкта у HashSet (1 -> 99): size = 1, contains(first) = false, contains(new Title(99)) = false, contains(new Title(1)) = false""")

    # --- ВИСНОВОК ---
    add_p("Висновок", font_size=13, bold=True, space_after=Pt(4))
    add_p(
        "Під час виконання практичної роботи досліджено роботу узагальнених типів (Generics) у порівнянні з використанням Object, підтверджено контроль типів на етапі компіляції та принцип інваріантності через застосування wildcard ? extends Number. "
        "Виконано заміри часу вставки та пошуку для ArrayList, LinkedList і HashSet на 100 000 елементів, а також продемонстровано виникнення ConcurrentModificationException у циклі for-each і безпечне видалення через Iterator. "
        "На трьох варіантах класу Title перевірено контракти equals і hashCode в HashSet та зафіксовано втрату об'єкта для пошуку при зміні поля ключа після додавання до хеш-множини.",
        font_size=12, space_after=Pt(12)
    )

    # --- РЕПОЗИТОРІЙ ---
    add_p("Посилання на репозиторій:", font_size=13, bold=True, space_after=Pt(2))
    add_p("https://github.com/Prokhor1337/java/tree/pract-6", font_size=12, space_after=Pt(6))

    doc.save(output_path)
    print("Report generated successfully at:", output_path)

if __name__ == "__main__":
    create_report("C:/Users/PROsha/Desktop/pract-6/pract6_report.docx")
