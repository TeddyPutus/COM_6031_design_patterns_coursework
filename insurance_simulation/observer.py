from abc import ABC, abstractmethod
from typing import List


class PremiumObserver(ABC):
    # This is the observer interface - it's a universal contract for anyone who wants to listen to premium changes.
    # The Insurance system doesn't need to know what it's talking to, just that it has an update method

    @abstractmethod
    def update(self, new_premium: float):
        pass



class InsuranceCompany:
    # This is the subject. It maintains a list of subscribers to broadcast to.
    # Whenever the premium changes it loops over the observers and updates them.

    def __init__(self, base_premium: float):
        self._observers: List[PremiumObserver] = []
        self._premium: float = base_premium

    def attach(self, observer: PremiumObserver):
        # add an observer
        self._observers.append(observer)

    def set_premium(self, new_amount: float):
        print(f"\n[INSURANCE] Premium officially changed to £{new_amount}")
        self._premium = new_amount
        self._notify_all()

    def _notify_all(self):
        # Loops over any number and type of observers. Decouples notification from specific observer logic.
        # A new observer can be defined and this code would not need to change.
        for observer in self._observers:
            observer.update(self._premium)


# Concrete observers can react to the update however is required
class Customer(PremiumObserver):
    def update(self, new_premium: float):
        if new_premium > 200:
            print("  -> Customer: This is too expensive! Canceling policy.")
        else:
            print("  -> Customer: I can still afford this.")


class Regulator(PremiumObserver):
    def update(self, new_premium: float):
        print(f"  -> Regulator: Logging new premium £{new_premium} for legal audit.")


if __name__ == "__main__":
    print("--- Observer Pattern Simulation ---")
    insurance_company = InsuranceCompany(base_premium=150.0)

    # Entities subscribe to the broadcast
    insurance_company.attach(Customer())
    insurance_company.attach(Regulator())

    # Triggering the state change
    insurance_company.set_premium(180.0)
    insurance_company.set_premium(250.0)