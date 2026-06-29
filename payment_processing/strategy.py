from abc import ABC, abstractmethod


class PaymentStrategy(ABC):
    # This defines the universal contract for all payment methods. The main
    # checkout system only knows about this interface. As long as a strategy
    # implements execute_payment it will be compatible with the PaymentProcessor.

    @abstractmethod
    def execute_payment(self, amount: float) -> bool:
        pass


class CreditCardStrategy(PaymentStrategy):
    # Encapsulates all logic, credentials, and API calls specific to credit cards.
    # Changes to the credit card API will not affect PayPal or Crypto modules.

    def __init__(self, card_number: str, cvv: str):
        self.card_number = card_number
        self.cvv = cvv

    def execute_payment(self, amount: float) -> bool:
        print(f"[Credit Card Module] Authorising £{amount} against card ending in {self.card_number[-4:]}")
        return True


class PayPalStrategy(PaymentStrategy):
    def __init__(self, email: str):
        self.email = email

    def execute_payment(self, amount: float) -> bool:
        # Specific paypal logic e.g. authorising the user on paypal would go here, ensuring this logic is isolated
        # to paypal
        print(f"[PayPal Module] Routing £{amount} request to PayPal account: {self.email}")
        return True


class CryptoStrategy(PaymentStrategy):
    def __init__(self, wallet_address: str):
        self.wallet_address = wallet_address

    def execute_payment(self, amount: float) -> bool:
        print(f"[Crypto Module] Initiating transfer of £{amount} equivalent to {self.wallet_address}")
        return True


class PaymentProcessor:
    # This is the client-facing system (the Context in the strategy pattern). It maintains a reference to the active
    # strategy and delegates the actual processing to it. Payment specific logic is contained in the strategy.

    def __init__(self):
        self._strategy: PaymentStrategy = None

    def set_payment_method(self, strategy: PaymentStrategy):
        # Allows swapping the payment method at runtime
        self._strategy = strategy

    def process_checkout(self, amount: float):
        if not self._strategy:
            raise ValueError("No payment method selected.")

        # Delegates execution to the selected strategy
        success = self._strategy.execute_payment(amount)
        if success:
            print("[SYSTEM] Checkout complete.\n")


if __name__ == "__main__":
    print("--- Strategy Pattern ---")
    checkout = PaymentProcessor()

    # User can select strategies, in this case switching to crypto or paypal
    checkout.set_payment_method(PayPalStrategy("user@example.com"))
    checkout.process_checkout(150.00)

    checkout.set_payment_method(CryptoStrategy("0xABC123DEF456"))
    checkout.process_checkout(89.99)