package model;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import org.junit.jupiter.params.provider.ValueSource;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

class SubscriptionTest {

    @Test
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
    }

    @ParameterizedTest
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
    }
}
