from typing import Any

from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "The ee definition tables are not in this tree, so there is nothing to copy."

    def add_arguments(self, parser: Any) -> None:
        parser.add_argument("--kind", choices=["event", "property"], required=True)
        parser.add_argument("--batch-size", type=int, default=200)
        parser.add_argument("--sleep-seconds", type=float, default=1.0)
        parser.add_argument("--start-after", default=None)
        parser.add_argument("--max-batches", type=int, default=None)

    def handle(self, *args: Any, **options: Any) -> None:
        raise CommandError("the ee definition tables are not in this tree")
