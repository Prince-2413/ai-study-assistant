from main import summarise, make_flashcards

def test_summarise():
    assert summarise("One. Two. Three. Four.") == "One. Two. Three."

def test_flashcards():
    cards = make_flashcards("DBMS: Database Management System\nSQL: Query language")
    assert len(cards) == 2
    assert cards[0]["question"] == "What is DBMS?"

if __name__ == "__main__":
    test_summarise(); test_flashcards(); print("TESTS PASSED")
