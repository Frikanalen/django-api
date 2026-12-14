"""
Email addresses are usernames, and people type them in whatever case
they like. One mailbox must be one account, found however it is typed.
"""

from datetime import timedelta

import pytest
from django.db import IntegrityError, connection
from django.db.migrations.executor import MigrationExecutor
from django.urls import reverse
from django.utils import timezone
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from fk.forms import UserCreationForm
from fk.models import User

pytestmark = pytest.mark.django_db

PASSWORD = "correct horse battery staple"


def test_addresses_are_stored_in_lower_case() -> None:
    created = User.objects.create_user(email=" Ola.Nordmann@Example.NO ", password=PASSWORD)
    saved = User.objects.create(email="Kari@Example.no")

    assert created.email == "ola.nordmann@example.no"
    saved.refresh_from_db()
    assert saved.email == "kari@example.no"


def test_login_ignores_case() -> None:
    User.objects.create_user(email="ola@example.no", password=PASSWORD)

    response = APIClient().post(
        reverse("api-user-login"), {"email": "OLA@Example.no", "password": PASSWORD}, format="json"
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.json()["email"] == "ola@example.no"


def test_token_login_ignores_case() -> None:
    User.objects.create_user(email="ola@example.no", password=PASSWORD)

    response = APIClient().post(
        reverse("api-token-auth"),
        {"username": "Ola@Example.NO", "password": PASSWORD},
        format="json",
    )

    assert response.status_code == status.HTTP_200_OK


def test_registration_refuses_an_address_that_differs_only_in_case() -> None:
    User.objects.create_user(email="ola@example.no", password=PASSWORD)

    response = APIClient().post(
        reverse("api-user-create"),
        {"email": "Ola@Example.no", "password": PASSWORD, "first_name": "Ola", "last_name": "N"},
        format="json",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert User.objects.count() == 1


def test_admin_creation_form_refuses_an_address_that_differs_only_in_case() -> None:
    User.objects.create_user(email="ola@example.no", password=PASSWORD)

    form = UserCreationForm(
        data={"email": "OLA@example.no", "password1": PASSWORD, "password2": PASSWORD}
    )

    assert not form.is_valid()
    assert "email" in form.errors


def test_the_database_refuses_a_case_variant_written_around_save() -> None:
    User.objects.create(email="ola@example.no")
    other = User.objects.create(email="kari@example.no")

    with pytest.raises(IntegrityError):
        User.objects.filter(pk=other.pk).update(email="OLA@example.no")


OLD_MIGRATION = ("fk", "0065_remove_video_upload_token")
NEW_MIGRATION = ("fk", "0067_user_email_ci_unique")


@pytest.fixture
def back_to_latest():
    yield
    executor = MigrationExecutor(connection)
    executor.migrate(executor.loader.graph.leaf_nodes())


@pytest.mark.django_db(transaction=True)
@pytest.mark.usefixtures("back_to_latest")
def test_migration_lowercases_existing_addresses() -> None:
    executor = MigrationExecutor(connection)
    executor.migrate([OLD_MIGRATION])
    OldUser = executor.loader.project_state([OLD_MIGRATION]).apps.get_model("fk", "User")
    mixed = OldUser.objects.create(email="Ola.Nordmann@Example.NO")

    executor = MigrationExecutor(connection)
    executor.migrate([NEW_MIGRATION])

    assert User.objects.get(pk=mixed.pk).email == "ola.nordmann@example.no"


@pytest.mark.django_db(transaction=True)
@pytest.mark.usefixtures("back_to_latest")
def test_migration_deletes_a_duplicate_that_only_has_login_data() -> None:
    executor = MigrationExecutor(connection)
    executor.migrate([OLD_MIGRATION])
    old_apps = executor.loader.project_state([OLD_MIGRATION]).apps
    OldUser = old_apps.get_model("fk", "User")
    stale = OldUser.objects.create(
        email="Ola@example.no", last_login=timezone.now() - timedelta(days=900)
    )
    Token.objects.create(key="a" * 40, user_id=stale.pk)
    used = OldUser.objects.create(email="ola@example.no", last_login=timezone.now())

    executor = MigrationExecutor(connection)
    executor.migrate([NEW_MIGRATION])

    assert list(User.objects.values_list("pk", "email")) == [(used.pk, "ola@example.no")]


@pytest.mark.django_db(transaction=True)
@pytest.mark.usefixtures("back_to_latest")
def test_migration_stops_when_both_duplicates_own_content() -> None:
    executor = MigrationExecutor(connection)
    executor.migrate([OLD_MIGRATION])
    old_apps = executor.loader.project_state([OLD_MIGRATION]).apps
    OldUser = old_apps.get_model("fk", "User")
    Organization = old_apps.get_model("fk", "Organization")
    first = OldUser.objects.create(email="ola@example.no", last_login=timezone.now())
    second = OldUser.objects.create(email="Ola@example.no")
    organization = Organization.objects.create(name="Duplicate test", editor=second)

    executor = MigrationExecutor(connection)
    with pytest.raises(
        RuntimeError, match=rf"ola@example.no: user ids \[{first.pk}, {second.pk}\]"
    ):
        executor.migrate([NEW_MIGRATION])

    organization.delete()
    OldUser.objects.filter(pk=second.pk).delete()
