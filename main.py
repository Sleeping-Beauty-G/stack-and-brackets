
class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return self.items == []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None

    def size(self):
        return len(self.items)


def is_balanced(sequence):
    stack = Stack()
    brackets = {')': '(', ']': '[', '}': '{'}

    for char in sequence:
        if char in brackets.values():  # если открывающая скобка
            stack.push(char)
        elif char in brackets.keys():  # если закрывающая скобка
            if stack.is_empty() or stack.pop() != brackets[char]:
                return "Несбалансированно"

    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"


y = [
    "(((([{}]))))",
    "[([])((([[[]]])))]{()}",
    "{{[()]}}",
    "}{",
    "{{[(])]}",
    "[[{())}]"
]

for i in y:
    print(f"{i}: {is_balanced(i)}")







