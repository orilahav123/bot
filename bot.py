
from datetime import datetime

import sqlite3
conn = sqlite3.connect("memories.db")
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS memories(
id INTEGER PRIMARY KEY,
text TEXT,
create_time TEXT
)
""")


def found_in(memory,search):
    prefixes = ["ל", "מ", "ב", "ה", "ו"]
    good_memory = memory.split()
    search = search.strip(".")
    for word in good_memory:
        word = word.strip(".")
        if len(word)> 0:
            if word[0] in prefixes and word[1:] == search or word == search:
                return True
    return False

def recall(query):
    words = query.split()
    results = []
    for row in cur.execute("SELECT text, create_time FROM memories"):
        all_words = True
        for word in words:
            if not found_in(row[0], word):
                all_words = False
        if all_words == True:
            results.append(row)
    return results

def forget(number_text):
    if number_text.isdigit():
        num = int(number_text)
        cur.execute("DELETE FROM memories WHERE id = ?", (num,))
        conn.commit()
        if cur.rowcount == 0:
            return "number doesnt exist"
        return "forgotten"
    else:
        return "please select number from the list"


def main():
    sentence = " "
    while sentence.lower() != "exit":
        sentence = input(" ")
        parts = sentence.split(" ", 1)
        parts[0] = parts[0].lower()
        if parts[0] == "remember":
            if len(parts) > 1:
                now = datetime.now().strftime("%Y-%m-%d %H:%M")
                cur.execute("INSERT INTO memories (text, create_time) VALUES (?, ?)", (parts[1], now))
                conn.commit()
                print("saved")
            else:
                print("remember what?")
        elif parts[0] == "list":
            for row in cur.execute("SELECT id, text, create_time FROM memories"):
                print(row[0], row[1], "(" + row[2] + ")")
        elif parts[0] == "forget":
            if len(parts) > 1:
                message = forget(parts[1])
                print(message)
            else:
                print("which number to forget?")
        elif parts[0] == "recall":
            if len(parts) > 1:
                results = recall(parts[1])
                if len(results) == 0:
                    print("memory doesnt exist")
                else:
                    for row in results:
                        print(row[0], "(" + row[1] + ")")
            else:
                print("recall what?")             

if __name__ == "__main__":
    main()