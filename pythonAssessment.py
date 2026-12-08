def count_specific_word(text, word):
    count = 0
    word = word.lower().strip(".,!?;:'\"()[]{}")
    for current_word in text.split():
        current_word = current_word.lower().strip(".,!?;:'\"()[]{}")
        if current_word == word:
            count += 1
    return count

def identify_most_common_word(text):
    word_counts = {}
    for current_word in text.split():
        current_word = current_word.lower().strip(".,!?;:'\"()[]{}")
        if current_word:
            word_counts[current_word] = word_counts.get(current_word, 0) + 1

    if not word_counts:
        return None

    return max(word_counts, key=word_counts.get)


print(count_specific_word("Boomerang Boomerang", "boomerang"))


def calculate_average_word_length(text):
    cleaned_words = []

    for word in text.split():
        cleaned_word = word.strip(".,!?;:'\"()[]{}")
        if cleaned_word:
            cleaned_words.append(cleaned_word)

    if not cleaned_words:
        return 0.0
    else:
        total_length = sum(len(word) for word in cleaned_words)
        return total_length / len(cleaned_words)


def count_paragraphs(text):
    if not text.strip():
        return 0

    count = 0
    index = 0
    paragraphs = text.split("\n\n")

    while index < len(paragraphs):
        if paragraphs[index].strip():
            count += 1
        index += 1

    return count


def count_sentences(text):
    if not text.strip():
        return 0

    count = 0

    for character in text:
        if character in ".!?":
            count += 1

    if count == 0:
        return 1
    else:
        return count