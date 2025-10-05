from collections import deque

class Stack:
    def __init__(self):
        self.container = deque()

    def push(self, val):
        self.container.append(val)

    def pop(self):
        return self.container.pop()

    def peek(self):
        return self.container[-1]

    def is_empty(self):
        return len(self.container) == 0

    def size(self):
        return len(self.container)

def is_balanced(s):
    stack = Stack()
    for char in s:
        if char == '{' or char == '[' or char == '(':
            stack.push(char)
        else:
            stack.pop()
    return stack.is_empty()

if __name__ == '__main__':
    print(is_balanced("{{}}"))
    print(is_balanced("({a+b})"))
    print(is_balanced("))((a+b}{") )
    print(is_balanced("((a+b))"))
    print(is_balanced("))") )
    print(is_balanced("[a+b]*(x+2y)*{gg+kk}"))