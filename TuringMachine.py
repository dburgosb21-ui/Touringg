from Tape import Tape
from TransitionFunction import TransitionFunction

class TuringMachine:
    def __init__(self, states, input_alphabet, tape_alphabet,
                 blank_symbol, initial_state, accept_states, transitions):
        self.states = set(states)
        self.input_alphabet = set(input_alphabet)
        self.tape_alphabet = set(tape_alphabet)
        self.blank_symbol = blank_symbol
        self.initial_state = initial_state
        self.accept_states = set(accept_states)
        self.transition_function = TransitionFunction(transitions)
        self.tape = None
        self.current_state = initial_state
        self.history = []

    def load_tape(self, input_string):
        """Carga una nueva cadena en la cinta."""
        self.tape = Tape(input_string, self.blank_symbol)
        self.current_state = self.initial_state
        self.history = [(self.current_state, str(self.tape))]

    def step(self):
        """Ejecuta un paso de la MT."""
        symbol = self.tape.read()
        action = self.transition_function.get(self.current_state, symbol)

        if not action:
            return False  

        new_state, write_symbol, direction = action
        self.tape.write(write_symbol)
        self.tape.move(direction)
        self.current_state = new_state
        self.history.append((self.current_state, str(self.tape)))
        return True

    def run(self, max_steps=1000):
        """Ejecuta la MT automáticamente hasta aceptar o detenerse."""
        steps = 0
        while self.current_state not in self.accept_states and steps < max_steps:
            if not self.step():
                return False
            steps += 1
        return self.current_state in self.accept_states