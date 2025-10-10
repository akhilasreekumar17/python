class Stack:
    def __init__(self):
        self.items = []
    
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
    
    def is_empty(self):
        return len(self.items) == 0


def is_balanced(string):
    stack = Stack()
    opening = "({["
    closing = ")}]"
    matching = {')': '(', '}': '{', ']': '['}

    for char in string:
        # consider only brackets
        if char in opening:
            stack.push(char)
        elif char in closing:
            if stack.is_empty() or stack.pop() != matching[char]:
                return "Not Balanced"

    # if stack empty, all brackets matched
    return "Balanced" if stack.is_empty() else "Not Balanced"


# -----------------------------
# Input and Output
# -----------------------------
if __name__ == "__main__":
    string = input("Enter the string: ")
    print(is_balanced(string))
