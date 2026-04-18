class StringReverse:
    def __init__(self, text):
        self.text = text
    def reverse_words(self):
        words = self.text.split()
        reversed_words = words[::-1]
        return " ".join(reversed_words)

input_text = "Hello world this is Python"
obj = StringReverse(input_text)
result = obj.reverse_words()
print(result)