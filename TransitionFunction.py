class TransitionFunction:
    def __init__(self, transitions=None):
        """
        transitions: diccionario con formato:
          { (estado, símbolo_lectura): (nuevo_estado, símbolo_escritura, dirección) }
        """
        self.transitions = transitions or {}

    def add(self, state, symbol, new_state, write_symbol, direction):
        """Agrega una nueva transición."""
        self.transitions[(state, symbol)] = (new_state, write_symbol, direction)

    def get(self, state, symbol):
        """Obtiene la transición según estado y símbolo leído."""
        return self.transitions.get((state, symbol), None)