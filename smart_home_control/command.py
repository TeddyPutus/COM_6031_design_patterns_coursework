from abc import ABC, abstractmethod
from typing import List

# Each subsystem of the smart home has its own class and methods. These are the receivers in this example.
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


class Command(ABC):
    # This defines a standard contract for all actions. The remote control
    # can interact with any concrete implementation, ensuring it remains decoupled
    # from the specific devices and their unique method names.
    @abstractmethod
    def execute(self): pass

    @abstractmethod
    def undo(self): pass


# Concrete implementations of the command interface
class LightOnCommand(Command):
    # By encapsulating the request, we can store it, pass it around, or
    # reverse it. The command knows exactly which receiver to call.
    # Because it is an object, it can be saved in a history list to undo
    # it later, or assign it to any button on the remote.

    def __init__(self, light: Light):
        self.light = light

    def execute(self):
        self.light.turn_on()

    def undo(self):
        self.light.turn_off()

class ThermostatSetCommand(Command):
    def __init__(self, thermostat: Thermostat, target_temp: int, previous_temp: int = 20):
        self.thermostat = thermostat
        self.target_temp = target_temp
        self.previous_temp = previous_temp # store previous temp so command can be undone

    def execute(self):
        self.thermostat.set_temperature(self.target_temp)

    def undo(self):
        self.thermostat.set_temperature(self.previous_temp)


class RemoteControl:
    # The remote is an invoker. It maps buttons to Command objects.
    # It does not contain any if/else logic determining how to operate a device.
    def __init__(self):
        self._buttons = {}
        self._history: List[Command] = [] #  history is stored so actions can be undone

    def set_command(self, button_id: str, command: Command):
        # Enables dynamic reassignment of buttons at runtime
        self._buttons[button_id] = command

    def press_button(self, button_id: str):
        if command := self._buttons.get(button_id):
            # if button is assigned, execute the command and append to history so it could be undone in future
            # as execute is part of the Command contract, this means the remote can control any device implementing it.
            command.execute()
            self._history.append(command)
        else:
            print(f"[Remote] Button {button_id} unassigned.")

    def press_undo(self):
        if self._history:
            print("\n[Remote] Pressing Undo...")
            last_command = self._history.pop()
            last_command.undo()


if __name__ == "__main__":
    print("--- Command Pattern Remote ---")
    remote = RemoteControl()
    living_room_light = Light()
    hallway_thermostat = Thermostat()

    # Client configures the remote with specific encapsulated actions
    remote.set_command("btn_1", LightOnCommand(living_room_light))
    remote.set_command("btn_2", ThermostatSetCommand(hallway_thermostat, 22))

    remote.press_button("btn_1")
    remote.press_button("btn_2")
    remote.press_undo()