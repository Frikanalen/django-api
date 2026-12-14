import django.db.models.functions.text
from django.db import migrations, models


class Migration(migrations.Migration):
    # Separate from 0066: Postgres refuses to build an index on a table
    # with pending (deferred) foreign-key checks, which deleting duplicate
    # accounts there leaves until that migration's transaction commits.

    dependencies = [
        ("fk", "0066_lowercase_user_emails"),
    ]

    operations = [
        migrations.AddConstraint(
            model_name="user",
            constraint=models.UniqueConstraint(
                django.db.models.functions.text.Lower("email"),
                name="fk_user_email_ci_unique",
            ),
        ),
    ]
