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
    add_p("з практичної роботи № 8\nКПЗ Java", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=Pt(14))
    add_p("Тема 8. Модульне тестування та керування залежностями.\nJUnit, параметризовані тести та Mockito",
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
    add_p("Практична робота № 8. Модульне тестування та керування залежностями",
          font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=Pt(8))

    add_p("Мета роботи: Набуття практичних навичок написання модульних тестів засобами JUnit, перевірки межових значень параметризованими тестами та ізоляції тестованого коду від залежностей за допомогою Mockito.",
          font_size=12, space_after=Pt(8))

    add_p("Завдання за варіантом: Варіант 0 (25 % 5 = 0)", font_size=12, bold=True, space_after=Pt(4))
    add_p("Клас і правило: Subscription.price(months): від 1 до 12 місяців, 199 грн/міс., від 6 місяців – знижка 10 %. Межі: 0, 1, 5, 6, 12, 13. Сервіс і залежності: RenewalService (тариф з PriceList, квитанція через EmailSender).",
          font_size=12, space_after=Pt(12))

    # --- ЗАВДАННЯ 1 ---
    add_p("1. Клас Subscription, тести Given-When-Then та навмисне ламання правила", font_size=13, bold=True, space_after=Pt(6))
    add_p("Код класу model/Subscription.java:", font_size=12, bold=True, space_after=Pt(2))
    add_code_text("""package model;

public class Subscription {
    private static final double MONTHLY_RATE = 199.0;
    private static final double DISCOUNT_MULTIPLIER = 0.90;

    public static double price(int months) {
        if (months < 1 || months > 12) {
            throw new IllegalArgumentException("Кількість місяців повинна бути від 1 до 12: " + months);
        }
        double total = months * MONTHLY_RATE;
        if (months >= 6) {
            total *= DISCOUNT_MULTIPLIER;
        }
        return total;
    }
}""")

    add_p("Три тести за схемою Given-When-Then у src/test/java/model/SubscriptionTest.java:", font_size=12, bold=True, space_after=Pt(2))
    add_code_text("""@Test
void shouldApplyTenPercentDiscountFromSixMonths() {
    int months = 6;

    double actualPrice = Subscription.price(months);

    assertEquals(1074.6, actualPrice, 0.001);
}

@Test
void shouldThrowForInvalidMonths() {
    int invalidMonths = -2;

    assertThrows(IllegalArgumentException.class, () -> Subscription.price(invalidMonths));
}

@Test
void shouldCalculateRegularPriceBelowSixMonths() {
    int months = 3;

    double actualPrice = Subscription.price(months);

    assertEquals(597.0, actualPrice, 0.001);
}""")

    add_p("Результат запуску mvn test на правильному коді (після повного набору тестів):", font_size=12, space_after=Pt(2))
    add_code_text("""[INFO] Running model.SubscriptionTest
[INFO] Tests run: 9, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.100 s -- in model.SubscriptionTest""")

    add_p("Навмисне ламання правила (зміна DISCOUNT_MULTIPLIER з 0.90 на 0.80 у Subscription.java):", font_size=12, bold=True, space_after=Pt(2))
    add_code_text("""[ERROR] Failures: 
[ERROR]   SubscriptionTest.shouldApplyTenPercentDiscountFromSixMonths:19 expected: <1074.6> but was: <955.2>
[ERROR]   SubscriptionTest.shouldCalculatePriceOnAllowedBoundaries:48 expected: <1074.6> but was: <955.2>
[ERROR]   SubscriptionTest.shouldCalculatePriceOnAllowedBoundaries:48 expected: <2149.2> but was: <1910.4>""")
    add_p("Пояснення: Для дробового розрахунку (1074.6) в assertEquals передається допустима похибка delta = 0.001, оскільки числа типу double у двійковій системі можуть давати незначну похибку представлення. Після зміни знижки з 10 % на 20 % тест одразу зафіксував розбіжність (expected 1074.6, actual 955.2).",
          font_size=12, space_after=Pt(10))

    # --- ЗАВДАННЯ 2 ---
    add_p("2. Параметризовані тести межових значень (@CsvSource та @ValueSource)", font_size=13, bold=True, space_after=Pt(6))
    add_code_text("""@ParameterizedTest
@CsvSource({
        "1, 199.0",
        "5, 995.0",
        "6, 1074.6",
        "12, 2149.2"
})
void shouldCalculatePriceOnAllowedBoundaries(int months, double expectedPrice) {
    double actualPrice = Subscription.price(months);

    assertEquals(expectedPrice, actualPrice, 0.001);
}

@ParameterizedTest
@ValueSource(ints = {0, 13})
void shouldThrowOnOutOfRangeBoundaries(int invalidMonths) {
    assertThrows(IllegalArgumentException.class, () -> Subscription.price(invalidMonths));
}""")

    add_p("Зміна межі у коді (if (months > 6) замість if (months >= 6)): тест падає рівно на 3-му рядку набору (6, 1074.6):", font_size=12, bold=True, space_after=Pt(2))
    add_code_text("""[ERROR] model.SubscriptionTest.shouldCalculatePriceOnAllowedBoundaries(int, double)[3] -- Time elapsed: 0.005 s <<< FAILURE!
org.opentest4j.AssertionFailedError: expected: <1074.6> but was: <1194.0>""")
    add_p("Пояснення: Перевірено всі межі діапазону та умови знижки: 0 і 13 (перші недопустимі значення за межами 1..12), 1 і 12 (крайні допустимі межі), 5 (останній місяць без знижки) та 6 (перший місяць зі знижкою 10 %). Зміна >= на > порушила лише межу 6 місяців, і параметризований тест точно вказав на рядок [3] (6 -> 1074.6 замість 1194.0), не перериваючи перевірку решти рядків.",
          font_size=12, space_after=Pt(10))

    # --- ЗАВДАННЯ 3 ---
    add_p("3. Сервіс RenewalService, тестування з Mockito (стаб і мок) та Java-агент", font_size=13, bold=True, space_after=Pt(6))
    add_p("Інтерфейси залежностей та сервіс (service/PriceList.java, EmailSender.java, RenewalService.java):", font_size=12, bold=True, space_after=Pt(2))
    add_code_text("""public interface PriceList {
    double getMonthlyRate(String plan);
}

public interface EmailSender {
    void sendReceipt(String email, String receipt);
}

public class RenewalService {
    private final PriceList priceList;
    private final EmailSender emailSender;

    public RenewalService(PriceList priceList, EmailSender emailSender) {
        this.priceList = priceList;
        this.emailSender = emailSender;
    }

    public double renew(String email, String plan, int months) {
        if (email == null || email.isBlank()) {
            throw new IllegalArgumentException("Email не може бути порожнім");
        }
        if (plan == null || plan.isBlank()) {
            throw new IllegalArgumentException("Назва тарифу не може бути порожньою");
        }
        if (months < 1 || months > 12) {
            throw new IllegalArgumentException("Кількість місяців повинна бути від 1 до 12: " + months);
        }

        double monthlyRate = priceList.getMonthlyRate(plan);
        if (monthlyRate <= 0) {
            throw new IllegalArgumentException("Тариф повинен бути більшим за 0: " + monthlyRate);
        }

        double total = months * monthlyRate;
        if (months >= 6) {
            total *= 0.90;
        }

        String receipt = String.format(Locale.US, "Передплата '%s' на %d міс.: %.2f грн", plan, months, total);
        emailSender.sendReceipt(email.strip(), receipt);
        return total;
    }
}""")

    add_p("Тест із Mockito у src/test/java/service/RenewalServiceTest.java:", font_size=12, bold=True, space_after=Pt(2))
    add_code_text("""@ExtendWith(MockitoExtension.class)
class RenewalServiceTest {

    @Mock
    private PriceList priceList;

    @Mock
    private EmailSender emailSender;

    @InjectMocks
    private RenewalService renewalService;

    @Test
    void shouldRenewSubscriptionAndSendReceipt() {
        when(priceList.getMonthlyRate("PRO")).thenReturn(200.0);

        double actualTotal = renewalService.renew("user@example.com", "PRO", 6);

        assertEquals(1080.0, actualTotal, 0.001);
        verify(emailSender).sendReceipt("user@example.com", "Передплата 'PRO' на 6 міс.: 1080.00 грн");
    }

    @Test
    void shouldNotSendEmailWhenMonthsInvalid() {
        assertThrows(IllegalArgumentException.class,
                () -> renewalService.renew("user@example.com", "PRO", 13));

        verifyNoInteractions(priceList, emailSender);
    }
}""")

    add_p("Повідомлення Mockito після коментування виклику emailSender.sendReceipt(...) у сервісі:", font_size=12, bold=True, space_after=Pt(2))
    add_code_text("""[ERROR] RenewalServiceTest.shouldRenewSubscriptionAndSendReceipt:34 
Wanted but not invoked:
emailSender.sendReceipt(
    "user@example.com",
    "Передплата 'PRO' на 6 міс.: 1080.00 грн"
);
-> at service.RenewalServiceTest.shouldRenewSubscriptionAndSendReceipt(RenewalServiceTest.java:34)
Actually, there were zero interactions with this mock.""")
    add_p("Відмінність стаба і моку в тесті: PriceList у нашому тесті виступає в ролі стаба (Stub) — він лише підставляє наперед задане вхідне значення тарифу (200.0) через when(...).thenReturn(...), щоб протестувати розрахунок у відриві від реального прайс-листа. EmailSender виступає в ролі моку (Mock) — він перевіряє побічний ефект (поведінку) через verify(...), гарантуючи, що сервіс дійсно передав сформовану квитанцію з точними аргументами.",
          font_size=12, space_after=Pt(6))

    add_p("Усунення попередження Java-агента Mockito через argLine у pom.xml:", font_size=12, bold=True, space_after=Pt(2))
    add_code_text("""Попередження до налаштування argLine:
Mockito is currently self-attaching to enable the inline-mock-maker. This will no longer work in future releases of the JDK.
WARNING: A Java agent has been loaded dynamically (.../byte-buddy-agent-1.15.4.jar)
WARNING: Dynamic loading of agents will be disallowed by default in a future release

Конфігурація у pom.xml (maven-dependency-plugin + maven-surefire-plugin):
<argLine>-javaagent:${net.bytebuddy:byte-buddy-agent:jar} -Dfile.encoding=UTF-8</argLine>""")

    add_p("Фінальний вивід mvn test після повернення правильного коду і налаштування argLine (попередження про динамічний агент зникло):", font_size=12, bold=True, space_after=Pt(2))
    add_code_text("""[INFO] -------------------------------------------------------
[INFO]  T E S T S
[INFO] -------------------------------------------------------
[INFO] Running model.SubscriptionTest
[INFO] Tests run: 9, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.100 s -- in model.SubscriptionTest
[INFO] Running service.RenewalServiceTest
[INFO] Tests run: 2, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.471 s -- in service.RenewalServiceTest
[INFO] 
[INFO] Results:
[INFO] 
[INFO] Tests run: 11, Failures: 0, Errors: 0, Skipped: 0
[INFO] 
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------""")

    # Висновок
    add_p("Висновок", font_size=13, bold=True, space_after=Pt(4))
    add_p(
        "Під час виконання практичної роботи розроблено модульні тести JUnit 5 для класу Subscription і сервісу RenewalService. "
        "За допомогою параметризованих тестів @CsvSource та @ValueSource перевірено всі межові значення (0, 1, 5, 6, 12, 13) і підтверджено виявлення помилки при зміні умови знижки та межі >= на >. "
        "Виконано тестування сервісу з ізоляцією залежностей через Mockito (стаб PriceList і мок EmailSender із перевіркою verify) та налаштовано argLine у maven-surefire-plugin для усунення попередження про динамічне завантаження Java-агента.",
        font_size=12, space_after=Pt(12)
    )

    # Посилання на репозиторій
    add_p("Посилання на репозиторій:", font_size=13, bold=True, space_after=Pt(2))
    add_p("https://github.com/Prokhor1337/java/tree/pract-8", font_size=12, space_after=Pt(6))

    doc.save(output_path)
    print("Report generated successfully at:", output_path)

if __name__ == "__main__":
    create_report("C:/Users/PROsha/Desktop/pract-8/pract8_report.docx")
