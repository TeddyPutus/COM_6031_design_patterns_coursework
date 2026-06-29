from abc import ABC, abstractmethod
from typing import List


class PaymentGateway:
    # This is the receiver. It holds the actual business logic for executing network requests.
    # The commands will call specific methods on this object.
    def charge(self, method_name: str, amount: float, credentials: str):
        print(f"[Gateway] Processing £{amount} via {method_name} using {credentials}")

    def refund(self, method_name: str, amount: float, credentials: str):
        print(f"[Gateway] Reversing £{amount} via {method_name} using {credentials}")


class PaymentCommand(ABC):
    # Forces all payment requests to be encapsulated as standalone objects with
    # standardised execute and undo methods, enabling queues and audit trails.
    @abstractmethod
    def execute(self): pass

    @abstractmethod
    def undo(self): pass


class ProcessPayPalCommand(PaymentCommand):
    # Turns a functional request into a storable object. It holds all the parameters
    # needed to execute the payment at a later time.
    def __init__(self, gateway: PaymentGateway, email: str, amount: float):
        self.gateway = gateway
        self.email = email
        self.amount = amount

    def execute(self):
        # Any specific logic e.g. signing into paypal could be held here
        self.gateway.charge("PayPal", self.amount, self.email)

    def undo(self):
        self.gateway.refund("PayPal", self.amount, self.email)


class ProcessCryptoCommand(PaymentCommand):
    def __init__(self, gateway: PaymentGateway, wallet: str, amount: float):
        self.gateway = gateway
        self.wallet = wallet
        self.amount = amount

    def execute(self):
        self.gateway.charge("Crypto", self.amount, self.wallet)

    def undo(self):
        self.gateway.refund("Crypto", self.amount, self.wallet)


class TransactionManager:
    # This is the invoker. It manages the lifecycle of the commands. By storing commands in
    # a history list, it can trigger rollbacks/refunds.

    def __init__(self):
        self._history: List[PaymentCommand] = []

    def execute_transaction(self, command: PaymentCommand):
        command.execute()
        self._history.append(command)

    def rollback_last_transaction(self):
        if self._history:
            print("[SYSTEM] Initiating rollback...")
            last_command = self._history.pop()
            last_command.undo()


if __name__ == "__main__":
    print("\n--- Command Pattern ---")
    gateway = PaymentGateway()
    manager = TransactionManager()

    # Encapsulate requests as commands at runtime
    cmd1 = ProcessPayPalCommand(gateway, "user@example.com", 150.00)
    cmd2 = ProcessCryptoCommand(gateway, "0xABC123", 89.99)

    # Execute transactions
    manager.execute_transaction(cmd1)
    manager.execute_transaction(cmd2)

    # Rollback the last transaction
    manager.rollback_last_transaction()