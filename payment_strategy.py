from abc import ABC, abstractmethod

#Strategy Interface
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> str:
        pass

#Concrete Strategies
class CreditCardPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        message = f"Processing credit card payment of ${amount}"
        print(message)
        return message

class PayPalPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        message = f"Processing PayPal payment of ${amount}"
        print(message)
        return message

class CryptoPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        message = f"Processing crypto payment of ${amount}"
        print(message)
        return message

#Apple Pay Strategy (no existing code modified)
class ApplePayPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        message = f"Processing Apple Pay payment of ${amount}"
        print(message)
        return message

#Context Class
class PaymentProcessor:
    def __init__(self):
        self._strategy: PaymentStrategy | None = None
    def set_strategy(self, strategy: PaymentStrategy) -> None:
        """Set or swap the current payment strategy."""
        if not isinstance(strategy, PaymentStrategy):
            raise TypeError("strategy must be an instance of PaymentStrategy")
        self._strategy = strategy
    def process_payment(self, amount: float) -> str:
        """Execute the payment using the currently set strategy."""
        if self._strategy is None:
            raise ValueError("No payment strategy set. Call set_strategy() first.")
        return self._strategy.pay(amount)

# Quick demo
if __name__ == "__main__":
    processor = PaymentProcessor()
    processor.set_strategy(CreditCardPayment())
    processor.process_payment(100)
    processor.set_strategy(PayPalPayment())
    processor.process_payment(250)
    processor.set_strategy(CryptoPayment())
    processor.process_payment(500)
    processor.set_strategy(ApplePayPayment())
    processor.process_payment(75)
