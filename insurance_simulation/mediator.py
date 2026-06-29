from abc import ABC, abstractmethod
from typing import List


class SimulationMediator(ABC):
    # Defines a contract for centralised communication.
    # Colleagues use this interface to broadcast events without
    # needing to know which other entities will handle them.

    @abstractmethod
    def notify(self, sender: object, event: str, payload: dict):
        pass


class BaseEntity:
    def __init__(self, mediator: SimulationMediator = None):
        # All entities take the mediator to broadcast messages on
        self.mediator = mediator


class InsuranceSystem(BaseEntity):
    def change_premium(self, new_amount: float):
        print(f"\n[INSURANCE] Premium officially changed to £{new_amount}")
        self.mediator.notify(self, "PREMIUM_CHANGED", {"amount": new_amount})


class Customer(BaseEntity):

    def __init__(self, name: str, max_rate: float):
        super().__init__()
        self.name = name
        self.max_rate = max_rate # each customer has a different max rate which can be used for negotiation

    def evaluate_bill(self, amount: float):
        if amount > self.max_rate:
            print(
                f"  -> {self.name}: Premium of £{amount} exceeds max budget (£{self.max_rate}). Initiating cancellation.")
            self.mediator.notify(self, "CANCEL_POLICY", {"amount": amount})
        else:
            print(f"  -> {self.name}: Bill accepted at £{amount}.")

    def evaluate_counter_offer(self, offer_amount: float):
        if offer_amount <= self.max_rate:
            print(f"  -> {self.name}: Accepts negotiated retention offer of £{offer_amount}.")
        else:
            print(f"  -> {self.name}: Rejects negotiated offer of £{offer_amount}. Policy officially canceled.")


class Broker(BaseEntity):
    def __init__(self, min_rate: float):
        super().__init__()
        self.min_rate = min_rate

    # The mediator controls the interactions based on notifications. Logic to determine which entity's methods
    # are called based on what notification is received. This allows for complex interactions between entities.
    def calculate_retention_offer(self, customer: Customer, current_bill: float):
        print(f"  -> Broker: Authorising minimum acceptable rate (£{self.min_rate}) for {customer.name}.")
        self.mediator.notify(self, "PROPOSE_OFFER", {
            "customer": customer,
            "offer_amount": self.min_rate
        })


class AgencyMediator(SimulationMediator):
    # If the Broker and Customer communicated directly, the Broker would need
    # to reference the Customer class to send an offer, creating tight coupling.
    # The Mediator isolates them and controls complex interactions

    def __init__(self, insurance: InsuranceSystem, broker: Broker):
        self.insurance = insurance
        self.insurance.mediator = self # mediator passes itself so entities can send notifications.

        self.broker = broker
        self.broker.mediator = self

        self.customers: List[Customer] = []

    def register_customer(self, customer: Customer):
        customer.mediator = self
        self.customers.append(customer)

    def notify(self, sender: object, event: str, payload: dict):
        if event == "PREMIUM_CHANGED":
            # Route new premium to all registered customers
            for customer in self.customers:
                customer.evaluate_bill(payload["amount"])

        elif event == "CANCEL_POLICY":
            # Route cancellation request from a specific Customer to the Broker
            # This occurs if the proposed increase is too high for the customer
            print(f"[MEDIATOR] Routing cancellation from {sender.name} to Broker.")
            self.broker.calculate_retention_offer(sender, payload["amount"])

        elif event == "PROPOSE_OFFER":
            # Route the Broker's counter-offer back to the specific Customer
            target_customer = payload["customer"]
            offer_amount = payload["offer_amount"]
            print(f"[MEDIATOR] Presenting Broker's counter-offer to {target_customer.name}.")
            target_customer.evaluate_counter_offer(offer_amount)



if __name__ == "__main__":
    print("--- Mediator Negotiation Simulation ---")

    # initialise core system and broker (Broker's absolute minimum is £210)
    ins = InsuranceSystem()
    brok = Broker(min_rate=210.0)
    mediator = AgencyMediator(ins, brok)

    # initialise multiple customers with different financial limits
    alice = Customer("Alice", max_rate=300.0)
    bob = Customer("Bob", max_rate=225.0)
    charlie = Customer("Charlie", max_rate=190.0)

    mediator.register_customer(alice)
    mediator.register_customer(bob)
    mediator.register_customer(charlie)

    # Triggers evaluation, cancellation and negotiation interactions via the mediator
    ins.change_premium(250.0)