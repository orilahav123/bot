import sqlite3
import bot
from bot import found_in


def setup_test_db():
    bot.conn = sqlite3.connect(":memory:")
    bot.cur = bot.conn.cursor()
    bot.cur.execute("CREATE TABLE memories(id INTEGER PRIMARY KEY, text TEXT, create_time TEXT)")

def test_found_in():
    assert found_in("אתמול הייתי בחיפה", "חיפה") == True
    assert found_in("אתמול הייתי לחיפה", "חיפה") == True
    assert found_in("טליה היא שחיפה", "חיפה") == False
    assert found_in("אתמול הייתי בחיפה.", "חיפה") == True
    assert found_in("אתמול הייתי בחיפה.", "חיפה.") == True
    assert found_in("אני בבית .", "פיצה") == False
    assert found_in("אני אוהב לאכול", "משה") == False

def test_recall_with_prefixes():
    setup_test_db()
    bot.cur.execute("INSERT INTO memories (text, create_time) VALUES (?, ?)", ("חיפה יפה", "2026-12-01 10:00"))
    bot.cur.execute("INSERT INTO memories (text, create_time) VALUES (?, ?)", ("אני גר בחיפה", "2026-12-01 10:00"))
    bot.cur.execute("INSERT INTO memories (text, create_time) VALUES (?, ?)", ("נסעתי לחיפה", "2026-12-01 10:00"))
    bot.cur.execute("INSERT INTO memories (text, create_time) VALUES (?, ?)", ("אמרו שחיפה רחוקה", "2026-12-01 10:00"))

    results = bot.recall("חיפה")

    texts = []
    for row in results:
        texts.append(row[0])

    assert len(texts) == 3
    assert "אני גר בחיפה" in texts
    assert "אמרו שחיפה רחוקה" not in texts

def test_recall_multiple_words():
    setup_test_db()
    bot.cur.execute("INSERT INTO memories (text, create_time) VALUES (?, ?)", ("אתמול הייתי בחיפה", "2026-12-01 10:00"))
    bot.cur.execute("INSERT INTO memories (text, create_time) VALUES (?, ?)", ("מחר נוסעים לחיפה", "2026-12-01 10:00"))
    bot.cur.execute("INSERT INTO memories (text, create_time) VALUES (?, ?)", ("נסעתי לחיפה", "2026-12-01 10:00"))
    bot.cur.execute("INSERT INTO memories (text, create_time) VALUES (?, ?)", ("אתמול אכלתי פיצה", "2026-12-01 10:00"))
    
    results = bot.recall("אתמול חיפה")

    texts = []
    for row in results:
        texts.append(row[0])

    assert len(texts) == 1
    assert "אתמול הייתי בחיפה" in texts
    assert "אתמול אכלתי פיצה" not in texts

def test_forget():
    setup_test_db()
    bot.cur.execute("INSERT INTO memories (text, create_time) VALUES (?, ?)", ("mor", "2026-11-09 16:08"))
    bot.cur.execute("INSERT INTO memories (text, create_time) VALUES (?, ?)", ("tom", "2026-11-09 13:47"))
    bot.cur.execute("INSERT INTO memories (text, create_time) VALUES (?, ?)", ("ori", "2026-11-12 12:48"))

    message = bot.forget("2")
    assert message == "forgotten"

    bot.cur.execute("SELECT COUNT(*) FROM memories")
    count = bot.cur.fetchone()[0]
    assert count == 2
