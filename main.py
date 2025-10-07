from TuringMachine import TuringMachine

def main():
    print("=== SIMULADOR DE MÁQUINA DE TURING ===")
    print("Lenguaje reconocido: L = { 0^n1^n | n ≥ 0 }")
    print("--------------------------------------")

    states = {"q0", "q1", "q2", "q_accept", "q_reject"}
    input_alphabet = {"0", "1"}
    tape_alphabet = {"0", "1", "X", "_"}
    blank_symbol = "_"
    initial_state = "q0"
    accept_states = {"q_accept"}

    transitions = {
        ("q0", "X"): ("q0", "X", "R"),
        ("q0", "0"): ("q1", "X", "R"),
        ("q0", "1"): ("q_reject", "1", "R"),
        ("q0", "_"): ("q_accept", "_", "R"),

        ("q1", "X"): ("q1", "X", "R"),
        ("q1", "0"): ("q1", "0", "R"),
        ("q1", "1"): ("q2", "X", "L"),
        ("q1", "_"): ("q_reject", "_", "R"),

        ("q2", "X"): ("q0", "X", "R"),
        ("q2", "0"): ("q2", "0", "L"),
        ("q2", "1"): ("q2", "1", "L"),
        ("q2", "_"): ("q0", "_", "R")
    }

    tm = TuringMachine(states, input_alphabet, tape_alphabet,
                       blank_symbol, initial_state, accept_states, transitions)

    cadena = input("Ingrese una cadena de 0s y 1s: ").strip()
    if any(c not in {"0", "1"} for c in cadena):
        print("Error: la cadena solo puede contener 0 y 1.")
        return

    tm.load_tape(cadena)
    aceptada = tm.run()

    print("\n--- RESULTADO ---")
    if aceptada:
        print("✅ La cadena fue ACEPTADA.")
    else:
        print("❌ La cadena fue RECHAZADA.")

    print("\n--- HISTORIAL DE CONFIGURACIONES ---")
    for estado, cinta in tm.history:
        print(f"{estado:10s} : {cinta}")

if __name__ == "__main__":
    main()