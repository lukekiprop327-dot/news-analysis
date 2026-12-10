import re
with open("article.txt", "r", encoding="utf-8") as file:
    article = file.read()

import re

# 1. Count a specific word
def count_specific_word(text, search_word):
    if not search_word:
        return 0

    text = text.lower()
    search_word = search_word.lower()

    count = 0
    position = 0

    while True:
        position = text.find(search_word, position)

        if position == -1:
            break

        count += 1
        position += len(search_word)

    return count


# 2. Identify the most common word
def identify_most_common_word(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    if not words:
        return None

    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    return max(word_count, key=word_count.get)


# 3. Calculate average word length
def calculate_average_word_length(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text)

    if not words:
        return 0.0

    total_length = 0

    for word in words:
        total_length += len(word)

    return total_length / len(words)


# 4. Count paragraphs
def count_paragraphs(text):
    if not text.strip():
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())

    return len([p for p in paragraphs if p.strip()])


# 5. Count sentences
def count_sentences(text):
    if not text.strip():
        return 1

    sentences = re.findall(r"[.!?]+", text)

    return len(sentences)


# 6. Read and analyze the article
def main():
    with open("article.txt", "r", encoding="utf-8") as file:
        article = file.read()

    print("NEWS ARTICLE ANALYSIS")
    print("---------------------")

    print("Specific word count:",
          count_specific_word(article, "Apple"))

    print("Most common word:",
          identify_most_common_word(article))

    print("Average word length:",
          calculate_average_word_length(article))

    print("Number of paragraphs:",
          count_paragraphs(article))

    print("Number of sentences:",
          count_sentences(article))


if __name__ == "__main__":
    main()
