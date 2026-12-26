from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("news", "0004_bulletin_article"),
    ]

    operations = [
        migrations.AlterField(
            model_name="bulletin",
            name="article",
            field=models.TextField(
                blank=True,
                default="",
                help_text="The full article on the website, in Markdown. Empty: no article.",
                max_length=200000,
            ),
        ),
    ]
