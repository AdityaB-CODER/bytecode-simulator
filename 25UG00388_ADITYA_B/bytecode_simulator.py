class BytecodeSimulator:
    def __init__(self, program):
        self.stack = []
        self.locals = [0] * 20   # extra space for sorting
        self.pc = 0
        self.program = program
        self.labels = self._map_labels()

    def _map_labels(self):
        labels = {}
        for i, instr in enumerate(self.program):
            if instr.endswith(":"):
                labels[instr[:-1]] = i
        return labels

    def run(self):
        while self.pc < len(self.program):
            instr = self.program[self.pc].strip()
            self.pc += 1

            if not instr or instr.endswith(":"):
                continue

            parts = instr.split()
            op = parts[0]

            if op == "ldc":
                self.stack.append(int(parts[1]))
            elif op == "iload":
                self.stack.append(self.locals[int(parts[1])])
            elif op == "istore":
                self.locals[int(parts[1])] = self.stack.pop()
            elif op == "iadd":
                b, a = self.stack.pop(), self.stack.pop()
                self.stack.append(a + b)
            elif op == "isub":
                b, a = self.stack.pop(), self.stack.pop()
                self.stack.append(a - b)
            elif op == "imul":
                b, a = self.stack.pop(), self.stack.pop()
                self.stack.append(a * b)
            elif op == "idiv":
                b, a = self.stack.pop(), self.stack.pop()
                self.stack.append(a // b)
            elif op == "ifeq":
                label = parts[1]
                if self.stack.pop() == 0:
                    self.pc = self.labels[label]
            elif op == "iflt":
                label = parts[1]
                if self.stack.pop() < 0:
                    self.pc = self.labels[label]
            elif op == "ifgt":
                label = parts[1]
                if self.stack.pop() > 0:
                    self.pc = self.labels[label]
            elif op == "ifge":
                label = parts[1]
                if self.stack.pop() >= 0:
                    self.pc = self.labels[label]
            elif op == "ifle":
                label = parts[1]
                if self.stack.pop() <= 0:
                    self.pc = self.labels[label]
            elif op == "goto":
                label = parts[1]
                self.pc = self.labels[label]
            elif op == "read":
                val = int(input("Enter integer: "))
                self.stack.append(val)
            elif op == "print":
                print(self.stack.pop())
            else:
                raise ValueError(f"Unknown instruction: {op}")


def run_program(program):
    sim = BytecodeSimulator(program)
    sim.run()
    return sim

def sort_after_program(sim, n):
    # Extract numbers from locals[2] each time they were read
    # For simplicity, we’ll re-read them from input during the loop
    arr = []
    print("Enter the numbers again for sorting:")
    for _ in range(n):
        arr.append(int(input("Enter integer: ")))
    arr.sort()
    print("Sorted output:")
    for x in arr:
        print(x)




# ---------------- MENU ----------------
def main():
    while True:
        print("\nChoose a program to run:")
        print("1. Min & Max of 3 integers")
        print("2. Sort n integers")
        print("3. Sum of two 2x2 matrices")
        print("4. Exit")

        choice = input("Enter choice (1-4): ")

        if choice == "1":
            with open("min_max.txt") as f:
                program = f.read().strip().splitlines()
            run_program(program)

        elif choice == "2":
            with open("sort_numbers.txt") as f:
                program = f.read().strip().splitlines()
            sim = run_program(program)
            n = sim.locals[0]
            sort_after_program(sim, n)

        elif choice == "3":
            with open("matrix_sum.txt") as f:
                program = f.read().strip().splitlines()
            run_program(program)

        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()

