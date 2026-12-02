package ua.vendor.trial;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

import java.time.Clock;
import java.time.Instant;
import java.time.LocalDate;
import java.time.ZoneId;
import java.time.ZoneOffset;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

class TrialPolicyTest {

    private static final ZoneId KYIV_ZONE = ZoneId.of("Europe/Kyiv");
    private static final Clock FIXED_KYIV_CLOCK = Clock.fixed(
            LocalDate.of(2026, 5, 10).atTime(12, 0).atZone(KYIV_ZONE).toInstant(),
            KYIV_ZONE
    );

    private static TrialPolicy policyWithClock(Clock clock) {
        return Vendor.build(Integer.getInteger("build", 1), clock);
    }

    @Test
    void shouldChargeZeroOnRegistrationDay() {
        TrialPolicy policy = policyWithClock(FIXED_KYIV_CLOCK);
        LocalDate registered = LocalDate.of(2026, 5, 10);

        int amount = policy.chargeAmount(registered, null);

        assertEquals(0, amount);
    }

    @Test
    void shouldChargeZeroOnSeventhCalendarDayInclusive() {
        TrialPolicy policy = policyWithClock(FIXED_KYIV_CLOCK);
        // May 4..May 10 is 7 calendar days inclusive (4, 5, 6, 7, 8, 9, 10)
        LocalDate registered = LocalDate.of(2026, 5, 4);

        int amount = policy.chargeAmount(registered, null);

        assertEquals(0, amount);
    }

    @Test
    void shouldChargeFullPriceOnEighthDayWithoutCancellation() {
        TrialPolicy policy = policyWithClock(FIXED_KYIV_CLOCK);
        // May 3..May 9 was the 7-day trial; May 10 is day 8
        LocalDate registered = LocalDate.of(2026, 5, 3);

        int amount = policy.chargeAmount(registered, null);

        assertEquals(199, amount);
    }

    @Test
    void shouldChargeFullPriceWhenMoreThanOneMonthPassed() {
        TrialPolicy policy = policyWithClock(FIXED_KYIV_CLOCK);
        // Catches bugs using Period.between().getDays() instead of total days
        LocalDate registered = LocalDate.of(2026, 4, 8);

        int amount = policy.chargeAmount(registered, null);

        assertEquals(199, amount);
    }

    @Test
    void shouldHandleYearBoundaryCorrectly() {
        Clock janThirdClock = Clock.fixed(
                LocalDate.of(2026, 1, 3).atTime(12, 0).atZone(KYIV_ZONE).toInstant(),
                KYIV_ZONE
        );
        TrialPolicy policy = policyWithClock(janThirdClock);
        // Dec 28..Jan 3 = 7 calendar days inclusive
        assertEquals(0, policy.chargeAmount(LocalDate.of(2025, 12, 28), null));
        // Dec 27..Jan 2 -> Jan 3 is day 8
        assertEquals(199, policy.chargeAmount(LocalDate.of(2025, 12, 27), null));
    }

    @ParameterizedTest
    @CsvSource({
            "2026-05-01, 2026-05-01, 0",
            "2026-05-01, 2026-05-07, 0",
            "2026-05-01, 2026-05-08, 199",
            "2026-04-01, 2026-05-03, 199"
    })
    void shouldApplyCancellationRulesCorrectly(LocalDate registered, LocalDate cancelled, int expectedAmount) {
        TrialPolicy policy = policyWithClock(FIXED_KYIV_CLOCK);

        int actualAmount = policy.chargeAmount(registered, cancelled);

        assertEquals(expectedAmount, actualAmount);
    }

    @Test
    void shouldChargeZeroWhenCancelledOnLastTrialDayWhileTrialStillActive() {
        TrialPolicy policy = policyWithClock(FIXED_KYIV_CLOCK);
        LocalDate registered = LocalDate.of(2026, 5, 4);
        LocalDate cancelled = LocalDate.of(2026, 5, 10);

        int amount = policy.chargeAmount(registered, cancelled);

        assertEquals(0, amount);
    }

    @Test
    void shouldUseKyivTimeWhenClockZoneDiffers_MidnightShiftForward() {
        // 2026-06-10T22:30:00Z -> UTC date is 2026-06-10, Kyiv (UTC+3) date is 2026-06-11
        Clock utcClock = Clock.fixed(Instant.parse("2026-06-10T22:30:00Z"), ZoneOffset.UTC);
        TrialPolicy policy = policyWithClock(utcClock);

        // Registered on 2026-06-11 is TODAY in Kyiv (day 1 -> 0 UAH), not future
        assertEquals(0, policy.chargeAmount(LocalDate.of(2026, 6, 11), null));
        // Registered on 2026-06-04: trial June 4..June 10; June 11 in Kyiv is day 8 -> 199 UAH
        assertEquals(199, policy.chargeAmount(LocalDate.of(2026, 6, 4), null));
    }

    @Test
    void shouldUseKyivTimeWhenClockZoneDiffers_TokyoShiftBackward() {
        // 2026-06-10T18:00:00Z -> Tokyo (UTC+9) is 2026-06-11, Kyiv (UTC+3) is 2026-06-10
        Clock tokyoClock = Clock.fixed(Instant.parse("2026-06-10T18:00:00Z"), ZoneId.of("Asia/Tokyo"));
        TrialPolicy policy = policyWithClock(tokyoClock);

        // Registered 2026-06-04: in Kyiv (2026-06-10) this is day 7 -> 0 UAH
        assertEquals(0, policy.chargeAmount(LocalDate.of(2026, 6, 4), null));
        // Registered 2026-06-11 is tomorrow in Kyiv -> IllegalArgumentException
        assertThrows(IllegalArgumentException.class,
                () -> policy.chargeAmount(LocalDate.of(2026, 6, 11), null));
    }

    @Test
    void shouldThrowWhenRegisteredDateIsNull() {
        TrialPolicy policy = policyWithClock(FIXED_KYIV_CLOCK);

        assertThrows(IllegalArgumentException.class,
                () -> policy.chargeAmount(null, null));
        assertThrows(IllegalArgumentException.class,
                () -> policy.chargeAmount(null, LocalDate.of(2026, 5, 10)));
    }

    @Test
    void shouldThrowWhenRegisteredDateIsInFuture() {
        TrialPolicy policy = policyWithClock(FIXED_KYIV_CLOCK);
        LocalDate tomorrow = LocalDate.of(2026, 5, 11);

        assertThrows(IllegalArgumentException.class,
                () -> policy.chargeAmount(tomorrow, null));
    }

    @Test
    void shouldThrowWhenCancelledDateIsBeforeRegisteredDate() {
        TrialPolicy policy = policyWithClock(FIXED_KYIV_CLOCK);
        LocalDate registered = LocalDate.of(2026, 5, 5);
        LocalDate cancelledBefore = LocalDate.of(2026, 5, 4);

        assertThrows(IllegalArgumentException.class,
                () -> policy.chargeAmount(registered, cancelledBefore));
    }
}
