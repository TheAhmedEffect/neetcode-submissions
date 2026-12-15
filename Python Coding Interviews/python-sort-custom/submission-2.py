def get_words_length(words: list[str])->int:
    return len(words)

def sort_words(words: list[str])->list[str]:
    words.sort(key=get_words_length, reverse=True)
    return words

def get_numbers_length(numbers: list[int])->int:
    return abs(numbers)

def sort_numbers(numbers: list[int])->list[int]:
    numbers.sort(key=get_numbers_length)
    return numbers

print(sort_words(["cherry", "apple", "blueberry", "banana", "watermelon", "zucchini", "kiwi", "pear"]))

print(sort_numbers([1, -5, -3, 2, 4, 11, -19, 9, -2, 5, -6, 7, -4, 2, 6]))