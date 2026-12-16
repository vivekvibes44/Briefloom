from app.db.session import engine
from sqlalchemy import inspect


def test_database_and_app_settings_table_exist():
    inspector = inspect(engine)

    assert inspector.has_table("app_settings")
