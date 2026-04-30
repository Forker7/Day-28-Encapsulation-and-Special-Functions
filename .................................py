class StringReverse:

    def __init__(self, text):
        self.text = text   # encapsulation

    def reverse_words(self):
        words = self.text.split()      # split into words
        reversed_words = words[::-1]   # reverse list
        result = " ".join(reversed_words)
        return result


# Example
obj = StringReverse("I love Python programming")
print("Reversed string:", obj.reverse_words())