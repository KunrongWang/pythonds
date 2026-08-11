class Stack:
	def __init__(self):
		self.items = []

	def isEmpty(self):
		return self.items == []

	def push(self, x):
		self.items.append(x)

	def pop(self):
		return self.items.pop()

	def peek(self):
		if self.isEmpty():
			return None
		return self.items[len(self.items) - 1]

	def size(self):
		return len(self.items)

def parChecker(symbolString):
    pairs = {
        "(" : ")",
        "[" : "]",
        "{" : "}"
    }
    s = Stack()
    for symbol in symbolString:
        if symbol in pairs:
            s.push(symbol)
        else:
            if s.isEmpty():
                return False
            top = s.pop()
            if pairs[top] != symbol:
                return False
    return s.isEmpty()

def baseConverter(decNumber, base):
    stack = Stack()
    digits = "0123456789ABCDEF"
    if base < 2 or base > 16:
        return "Base must be between 2 and 16"
    while decNumber > 0:
        remainder = decNumber % base
        stack.push(remainder)
        decNumber = decNumber // base
    newString = ""
    while not stack.isEmpty():
        newString += digits[stack.pop()]
    return newString

def infixToPostfix(infixexpr):
    prec = {}
    prec["*"] = 3
    prec["/"] = 3
    prec["+"] = 2
    prec["-"] = 2
    prec["("] = 1
    opStack = Stack()
    postfixList = []
    tokenList = infixexpr.split()

    for token in tokenList:
        if token in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" or token in "0123456789":
            postfixList.append(token)
        elif token == '(':
            opStack.push(token)
        elif token == ')':
            topToken = opStack.pop()
            while topToken != '(':
                postfixList.append(topToken)
                topToken = opStack.pop()
        else:
            while (not opStack.isEmpty()) and (prec[opStack.peek()] >= prec[token]):
                postfixList.append(opStack.pop())
            opStack.push(token)

    while not opStack.isEmpty():
        postfixList.append(opStack.pop())

    return " ".join(postfixList)

if __name__ == "__main__":
    print(infixToPostfix("10 + 3 * 5 / ( 16 - 4 )"))