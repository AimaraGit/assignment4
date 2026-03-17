# Reflection Questions — Strategy Pattern

# 1. Why is the Strategy Pattern better than using many if/else statements?
With if/else, every new payment method requires editing the same block of code,
which grows fragile and hard to test over time. The Strategy Pattern eliminates
this by isolating each algorithm in its own class. Adding a new payment method
means writing a new class — nothing existing is touched or broken. The code also
becomes easier to read, test, and maintain because each class has a single,
clear responsibility.

# 2. What would happen if a new payment method (Apple Pay) needed to be added?
You simply create a new class ApplePayPayment that implements PaymentStrategy
and defines pay(amount). No changes are made to PaymentProcessor or any of the
existing strategy classes. This is demonstrated in the bonus section of the
implementation.

# 3. Which SOLID principle does this pattern support?
Primarily two:
- Open/Closed Principle (OCP)**: Classes are open for extension (add new
  strategies) but closed for modification (existing classes stay untouched).
- Single Responsibility Principle (SRP)**: Each strategy class is responsible
  for exactly one payment method's logic.
The pattern also supports the Dependency Inversion Principle because
PaymentProcessor depends on the abstract PaymentStrategy interface, not on
concrete implementations.

# 4. What would change if we removed the Strategy Pattern?
PaymentProcessor would need a chain of if/elif/else blocks to branch on payment
type. Every new payment method would require modifying that class, risking bugs
in already-working code. Unit testing becomes harder because you can't swap in an
isolated strategy — you must test through the whole processor. The code would
violate OCP and become increasingly difficult to maintain as the number of payment
methods grows.
