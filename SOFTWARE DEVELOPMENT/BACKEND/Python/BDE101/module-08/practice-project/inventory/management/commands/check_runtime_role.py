from django.core.management.base import BaseCommand, CommandError
from django.db import connection


class Command(BaseCommand):
    help = "Verify the isolated PostgreSQL runtime role can read but cannot write inventory."

    def handle(self, *args, **options):
        if connection.vendor != "postgresql":
            raise CommandError("Run in the PostgreSQL-backed web container")
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT current_user,
                    has_table_privilege(current_user, 'inventory_item', 'SELECT'),
                    has_table_privilege(current_user, 'inventory_item', 'INSERT'),
                    has_table_privilege(current_user, 'inventory_item', 'UPDATE'),
                    has_table_privilege(current_user, 'inventory_item', 'DELETE'),
                    has_table_privilege(current_user, 'inventory_item', 'TRUNCATE'),
                    has_schema_privilege(current_user, 'public', 'CREATE'),
                    (SELECT rolsuper OR rolcreatedb OR rolcreaterole
                     FROM pg_roles WHERE rolname = current_user)
                """
            )
            result = cursor.fetchone()
        if result != ("deploylab_reader", True, False, False, False, False, False, False):
            raise CommandError("Unexpected runtime role privileges")
        self.stdout.write("Runtime role verified: read-only inventory and no schema-create/admin privileges")
