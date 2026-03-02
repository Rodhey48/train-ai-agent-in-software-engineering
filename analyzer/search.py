from collections import Counter


def most_frequent_word(text: str) -> str:
    cleaned = (
        text.lower()
        .replace(",", "")
        .replace(".", "")
        .replace("!", "")
        .replace("?", "")   
    )

    words = cleaned.split()
    counter = Counter(words)
    most_common = counter.most_common(1)
    if most_common:
        return most_common[0][0]
    return ""

def count_word_occurrence(text: str, keyword:str ) -> int:
    cleaned_text = (
        text.lower()
        .replace(",", "")
        .replace(".", "")
        .replace("!", "")
        .replace("?", "")   
    )
    print(cleaned_text)
    cleaned_keyword = (
        keyword.lower()
        .replace(",", "")
        .replace(".", "")
        .replace("!", "")
        .replace("?", "")
        )
    print(cleaned_keyword)
    return cleaned_text.split().count(cleaned_keyword)