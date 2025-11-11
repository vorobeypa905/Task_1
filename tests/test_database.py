from database import Database


class TestDatabase:

    def test_available_buns(self):
        db = Database()
        assert isinstance(db.available_buns(), list) and len(db.available_buns()) > 0

    def test_available_ingredients(self):
        db = Database()
        assert isinstance(db.available_ingredients(), list) and len(db.available_ingredients()) > 0
