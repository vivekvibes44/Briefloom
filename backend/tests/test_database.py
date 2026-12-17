from datetime import UTC, datetime, timedelta
from uuid import uuid4

from app.db.session import SessionLocal, engine
from app.models import AuthSession, User, Workspace
from sqlalchemy import inspect, text


def test_required_database_tables_exist():
    inspector = inspect(engine)

    assert inspector.has_table("app_settings")
    assert inspector.has_table("users")
    assert inspector.has_table("auth_sessions")
    assert inspector.has_table("workspaces")


def test_authentication_and_workspace_constraints_exist():
    inspector = inspect(engine)

    user_constraints = inspector.get_unique_constraints("users")
    session_constraints = inspector.get_unique_constraints("auth_sessions")

    assert "uq_users_username" in {
        constraint["name"] for constraint in user_constraints
    }
    assert {
        "uq_auth_sessions_user_id",
        "uq_auth_sessions_token_hash",
    }.issubset(
        {constraint["name"] for constraint in session_constraints}
    )

    assert {
        "ix_auth_sessions_expires_at"
    }.issubset(
        {index["name"] for index in inspector.get_indexes("auth_sessions")}
    )

    assert {
        "ix_workspaces_user_created"
    }.issubset(
        {index["name"] for index in inspector.get_indexes("workspaces")}
    )


def test_sqlite_foreign_keys_are_enabled():
    with engine.connect() as connection:
        assert connection.execute(
            text("PRAGMA foreign_keys")
        ).scalar_one() == 1


def test_user_deletion_cascades_to_sessions_and_workspaces():
    user_id = str(uuid4())
    db = SessionLocal()

    try:
        user = User(
            id=user_id,
            username=f"cascade-test-{uuid4().hex}",
            password_hash="test-hash",
        )
        db.add(user)
        db.flush()

        db.add_all(
            [
                AuthSession(
                    user_id=user_id,
                    token_hash=uuid4().hex + uuid4().hex,
                    expires_at=datetime.now(UTC) + timedelta(hours=24),
                ),
                Workspace(
                    user_id=user_id,
                    name="Cascade test workspace",
                ),
            ]
        )
        db.commit()

        db.delete(user)
        db.commit()

        assert db.query(AuthSession).filter_by(user_id=user_id).count() == 0
        assert db.query(Workspace).filter_by(user_id=user_id).count() == 0

    finally:
        db.rollback()
        db.close()
