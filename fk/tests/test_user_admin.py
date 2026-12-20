import pytest
from django.urls import reverse

from fk.models import Organization, User

pytestmark = pytest.mark.django_db


@pytest.fixture
def staff(client, settings):
    settings.PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
    user = User.objects.create_user(email="admin@example.test")
    user.is_superuser = True
    user.save()
    client.force_login(user)
    return client


def test_user_change_page_lists_organizations_and_roles(staff):
    person = User.objects.create_user(email="person@example.test")
    edited = Organization.objects.create(name="Edited Org", editor=person, fkmember=True)
    edited.members.add(person)
    joined = Organization.objects.create(name="Joined Org", is_rogue=True)
    joined.members.add(person)
    Organization.objects.create(name="Unrelated Org")

    response = staff.get(reverse("admin:fk_user_change", args=[person.pk]))

    assert response.status_code == 200
    page = response.content.decode()
    edited_url = reverse("admin:fk_organization_change", args=[edited.pk])
    assert f'<a href="{edited_url}">Edited Org</a>: <strong>Editor, Member</strong>' in page
    assert "(Frikanalen member)" in page
    assert "Joined Org</a>: <strong>Member</strong> (suspended)" in page
    assert "Unrelated Org" not in page


def test_user_without_organizations(staff):
    person = User.objects.create_user(email="loner@example.test")
    response = staff.get(reverse("admin:fk_user_change", args=[person.pk]))
    assert "Not in any organization." in response.content.decode()


def test_user_list_searches_by_organization_name(staff):
    editor = User.objects.create_user(email="editor@example.test")
    member = User.objects.create_user(email="member@example.test")
    User.objects.create_user(email="other@example.test")
    org = Organization.objects.create(name="Searchable", editor=editor)
    org.members.add(member)

    response = staff.get(reverse("admin:fk_user_changelist"), {"q": "Searchable"})

    emails = {u.email for u in response.context["cl"].result_list}
    assert emails == {"editor@example.test", "member@example.test"}


def test_user_add_page_still_renders(staff):
    assert staff.get(reverse("admin:fk_user_add")).status_code == 200
