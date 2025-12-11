import os
import django
from django.apps import apps
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

OUTPUT_FILE = "backup_insert.sql"


def sql_escape(value):
    """Escape dangerous characters for SQL inserts."""
    if value is None:
        return "NULL"
    if isinstance(value, str):
        return "'" + value.replace("'", "''") + "'"
    return str(value)


def generate_insert_statements():
    app_models = apps.get_app_config("myapp").get_models()
    lines = []

    for model in app_models:
        model_name = model._meta.db_table
        fields = [f for f in model._meta.fields]

        qs = model.objects.all()
        if not qs.exists():
            continue  # skip empty tables

        for obj in qs:
            columns = []
            values = []

            for field in fields:
                col = field.column
                value = getattr(obj, field.name)

                # foreign key → store id
                if field.is_relation and field.many_to_one:
                    value = getattr(obj, field.name + "_id")

                columns.append(col)
                values.append(sql_escape(value))

            sql_line = (
                f"INSERT INTO {model_name} ({', '.join(columns)}) "
                f"VALUES ({', '.join(values)});"
            )
            lines.append(sql_line)

    return lines


if __name__ == "__main__":
    print("📦 Generating backup INSERT statements...")

    insert_lines = generate_insert_statements()

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for line in insert_lines:
            f.write(line + "\n")

    print(f"✅ Backup completed successfully!")
    print(f"📄 File saved as: {OUTPUT_FILE}")
