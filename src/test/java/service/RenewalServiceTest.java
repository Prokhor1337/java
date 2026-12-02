package service;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.verifyNoInteractions;
import static org.mockito.Mockito.when;

@ExtendWith(MockitoExtension.class)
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
}
