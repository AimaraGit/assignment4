import unittest
from payment_strategy import (
    PaymentProcessor,
    CreditCardPayment,
    PayPalPayment,
    CryptoPayment,
    ApplePayPayment,
)

class TestCreditCardPayment(unittest.TestCase):
    def test_pay_returns_correct_message(self):
        strategy = CreditCardPayment()
        result = strategy.pay(100)
        self.assertEqual(result, "Processing credit card payment of $100")
    def test_pay_with_decimal_amount(self):
        strategy = CreditCardPayment()
        result = strategy.pay(49.99)
        self.assertEqual(result, "Processing credit card payment of $49.99")

class TestPayPalPayment(unittest.TestCase):
    def test_pay_returns_correct_message(self):
        strategy = PayPalPayment()
        result = strategy.pay(100)
        self.assertEqual(result, "Processing PayPal payment of $100")
    def test_pay_with_large_amount(self):
        strategy = PayPalPayment()
        result = strategy.pay(9999)
        self.assertEqual(result, "Processing PayPal payment of $9999")

class TestCryptoPayment(unittest.TestCase):
    def test_pay_returns_correct_message(self):
        strategy = CryptoPayment()
        result = strategy.pay(100)
        self.assertEqual(result, "Processing crypto payment of $100")
    def test_pay_with_zero_amount(self):
        strategy = CryptoPayment()
        result = strategy.pay(0)
        self.assertEqual(result, "Processing crypto payment of $0")

class TestApplePayPayment(unittest.TestCase):
    def test_pay_returns_correct_message(self):
        strategy = ApplePayPayment()
        result = strategy.pay(75)
        self.assertEqual(result, "Processing Apple Pay payment of $75")

class TestPaymentProcessor(unittest.TestCase):
    def setUp(self):
        self.processor = PaymentProcessor()

    #Basic strategy execution
    def test_credit_card_strategy(self):
        self.processor.set_strategy(CreditCardPayment())
        result = self.processor.process_payment(100)
        self.assertEqual(result, "Processing credit card payment of $100")
    def test_paypal_strategy(self):
        self.processor.set_strategy(PayPalPayment())
        result = self.processor.process_payment(100)
        self.assertEqual(result, "Processing PayPal payment of $100")
    def test_crypto_strategy(self):
        self.processor.set_strategy(CryptoPayment())
        result = self.processor.process_payment(100)
        self.assertEqual(result, "Processing crypto payment of $100")

    #Strategy switching at runtime 
    def test_strategy_switching(self):
        self.processor.set_strategy(CreditCardPayment())
        result1 = self.processor.process_payment(200)
        self.processor.set_strategy(PayPalPayment())
        result2 = self.processor.process_payment(200)
        self.assertNotEqual(result1, result2)
        self.assertIn("credit card", result1)
        self.assertIn("PayPal", result2)
    def test_multiple_switches(self):
        strategies = [
            (CreditCardPayment(), "credit card"),
            (PayPalPayment(), "PayPal"),
            (CryptoPayment(), "crypto"),
            (ApplePayPayment(), "Apple Pay"),
        ]
        for strategy, keyword in strategies:
            self.processor.set_strategy(strategy)
            result = self.processor.process_payment(50)
            self.assertIn(keyword, result)

    #error cases
    def test_no_strategy_raises_error(self):
        with self.assertRaises(ValueError):
            self.processor.process_payment(100)
    def test_invalid_strategy_raises_type_error(self):
        with self.assertRaises(TypeError):
            self.processor.set_strategy("not a strategy")
    def test_same_strategy_reusable(self):
        strategy = CreditCardPayment()
        self.processor.set_strategy(strategy)
        r1 = self.processor.process_payment(100)
        r2 = self.processor.process_payment(200)
        self.assertIn("$100", r1)
        self.assertIn("$200", r2)

if __name__ == "__main__":
    unittest.main(verbosity=2)
