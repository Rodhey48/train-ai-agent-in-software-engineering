import sys
from analyzer.stats import count_characters, count_words, count_lines
from analyzer.search import most_frequent_word, count_word_occurrence

def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python main.py <file.txt> <keyword>")
        return  
    
    file_path = sys.argv[1]
    
    try:
        with open(file_path, "r") as file:
            text = file.read()
    except FileNotFoundError:
        print("file not found") 
        return
    
    print("Total characters:", count_characters(text))
    print("Total words:", count_words(text))
    print("Total lines:", count_lines(text))
    print("Most frequent word:", most_frequent_word(text))
    if len(sys.argv) == 3:
        keyword = sys.argv[2]
        print(keyword)
        print(f"Occurrences of '{keyword}':", count_word_occurrence(text, keyword))

if __name__ == "__main__":
    main()