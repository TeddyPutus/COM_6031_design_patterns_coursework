# Each subsystem of the smart home has its own class and methods
class Light:
    def turn_on(self):
        print("[Light] Switched ON")

    def turn_off(self):
        print("[Light] Switched OFF")


class Thermostat:
    def set_temperature(self, temp: int):
        print(f"[Thermostat] Set to {temp}°C")


class Door:
    def lock(self):
        print("[Door] Locked")

    def unlock(self):
        print("[Door] Unlocked")


class SmartHomeRemoteFacade:
    """
    The Facade provides a simple interface to a complex subsystem.
    Instead of the client interacting with three different devices, it interacts
    only with the remote, which delegates the calls directly to the devices.

    This hides the complexity of any action which might require interacting with multiple devices.
    """

    def __init__(self, light: Light, thermostat: Thermostat, door: Door):
        self.light = light
        self.thermostat = thermostat
        self.door = door

    def evening_mode(self):
        print("\n[Remote] Activating Evening Mode...")
        self.light.turn_on()
        self.thermostat.set_temperature(21)
        self.door.lock()

    def leave_home_mode(self):
        print("\n[Remote] Activating Leave Home Mode...")
        self.light.turn_off()
        self.thermostat.set_temperature(16)
        self.door.lock()

    def adjust_temp(self, temp: int):
        # Direct delegation
        self.thermostat.set_temperature(temp)


if __name__ == "__main__":
    print("\n--- Facade Pattern Remote ---")

    # Initialise subsystem components
    l = Light()
    t = Thermostat()
    d = Door()

    # Pass the subsystems into the Facade
    remote = SmartHomeRemoteFacade(l, t, d)

    # Client interacts strictly with the simple Facade methods, hiding complexity of interacting with each device
    remote.evening_mode()
    remote.leave_home_mode()