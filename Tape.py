class Tape:
    def __init__(self, input_string="", blank_symbol="_"):
        # Usamos un diccionario para representar posiciones infinitas
        self.tape = {i: symbol for i, symbol in enumerate(input_string)}
        self.blank_symbol = blank_symbol
        self.head = 0  # posición inicial del cabezal

    def read(self):
        """Lee el símbolo bajo el cabezal."""
        return self.tape.get(self.head, self.blank_symbol)

    def write(self, symbol):
        """Escribe un símbolo en la posición actual."""
        self.tape[self.head] = symbol

    def move(self, direction):
        """Mueve el cabezal una posición a la izquierda (L) o derecha (R)."""
        if direction == "R":
            self.head += 1
        elif direction == "L":
            self.head -= 1
        else:
            raise ValueError("Dirección inválida. Use 'L' o 'R'.")

    def __str__(self):
        """Devuelve una representación visual de la cinta."""
        if not self.tape:
            return f"[{self.blank_symbol}]"
        min_i = min(self.tape.keys())
        max_i = max(self.tape.keys())
        result = ""
        for i in range(min_i, max_i + 1):
            s = self.tape.get(i, self.blank_symbol)
            result += f"[{s}]" if i == self.head else s
        return result