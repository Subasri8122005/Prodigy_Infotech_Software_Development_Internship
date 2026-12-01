
import pytest
import contact_manager
from contact_manager import (
    add_contact,
    get_all_contacts,
    search_contacts,
    update_contact,
    delete_contact
)


@pytest.fixture
def temporary_storage(tmp_path, monkeypatch):
    test_file = tmp_path / "test_contacts.json"
    monkeypatch.setattr(contact_manager, "load_contacts", lambda: _load(test_file))
    monkeypatch.setattr(contact_manager, "save_contacts", lambda contacts: _save(test_file, contacts))


def _load(file_path):
    import json
    if not file_path.exists():
        return []
    return json.loads(file_path.read_text(encoding="utf-8"))


def _save(file_path, contacts):
    import json
    file_path.write_text(
        json.dumps(contacts, indent=4),
        encoding="utf-8"
    )


def test_add_contact(temporary_storage):
    contact = add_contact("Subasri", "9876543210", "subasri@gmail.com")
    assert contact["name"] == "Subasri"
    assert contact["phone"] == "9876543210"
    assert len(get_all_contacts()) == 1


def test_view_all_contacts(temporary_storage):
    add_contact("Subasri", "9876543210", "subasri@gmail.com")
    assert len(get_all_contacts()) == 1


def test_search_contact(temporary_storage):
    add_contact("Subasri", "9876543210", "subasri@gmail.com")
    results = search_contacts("subasri")
    assert len(results) == 1


def test_update_contact(temporary_storage):
    contact = add_contact("Subasri", "9876543210", "subasri@gmail.com")
    updated = update_contact(
        contact["id"],
        "Subasri S",
        "9876543211",
        "subasri.new@gmail.com"
    )
    assert updated["name"] == "Subasri S"
    assert updated["phone"] == "9876543211"


def test_delete_contact(temporary_storage):
    contact = add_contact("Subasri", "9876543210", "subasri@gmail.com")
    delete_contact(contact["id"])
    assert get_all_contacts() == []


def test_duplicate_phone(temporary_storage):
    add_contact("Subasri", "9876543210", "subasri@gmail.com")
    with pytest.raises(ValueError, match="Phone number already exists"):
        add_contact("Sri", "9876543210", "sri@gmail.com")


def test_duplicate_email(temporary_storage):
    add_contact("Subasri", "9876543210", "subasri@gmail.com")
    with pytest.raises(ValueError, match="Email address already exists"):
        add_contact("Sri", "9876543211", "subasri@gmail.com")


def test_invalid_name(temporary_storage):
    with pytest.raises(ValueError, match="Invalid contact name"):
        add_contact("A", "9876543210", "a@gmail.com")


def test_invalid_phone(temporary_storage):
    with pytest.raises(ValueError, match="Invalid phone number"):
        add_contact("Subasri", "abc123", "subasri@gmail.com")


def test_invalid_email(temporary_storage):
    with pytest.raises(ValueError, match="Invalid email address"):
        add_contact("Subasri", "9876543210", "invalid-email")


def test_search_empty_query(temporary_storage):
    assert search_contacts("") == []


def test_delete_nonexistent_contact(temporary_storage):
    with pytest.raises(ValueError, match="Contact not found"):
        delete_contact("invalid-id")
