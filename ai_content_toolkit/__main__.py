"""Command-line interface for the AI Content Automation Toolkit."""

from __future__ import annotations

import argparse
import os
import sys

from .client import generate
from .prompts import build_prompt, offline_template


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ai-content-toolkit",
        description="Generate business content with AI or offline templates.",
    )
    sub = parser.add_subparsers(dest="kind", required=True)

    p = sub.add_parser("product", help="Product description")
    p.add_argument("--name", required=True)
    p.add_argument("--audience", default="general customers")
    p.add_argument("--price", default="not specified")

    p = sub.add_parser("caption", help="Social media captions")
    p.add_argument("--topic", required=True)
    p.add_argument("--business", default="a small business")

    p = sub.add_parser("seo-outline", help="SEO blog outline")
    p.add_argument("--keyword", required=True)

    p = sub.add_parser("whatsapp", help="WhatsApp sales reply")
    p.add_argument("--customer-message", required=True)
    p.add_argument("--price", default="not specified")

    p = sub.add_parser("invoice-reminder", help="Payment reminder")
    p.add_argument("--client", required=True)
    p.add_argument("--amount", required=True)
    p.add_argument("--days-overdue", default="a few")

    for subparser in sub.choices.values():
        subparser.add_argument(
            "--offline",
            action="store_true",
            help="Use the built-in template instead of an AI API",
        )

    args = parser.parse_args(argv)
    fields = {
        key: value
        for key, value in vars(args).items()
        if key not in {"kind", "offline"} and value is not None
    }

    if args.offline or not os.environ.get("AI_API_KEY"):
        if not args.offline:
            print(
                "(No AI_API_KEY set — using offline template mode.)\n",
                file=sys.stderr,
            )
        print(offline_template(args.kind, **fields))
    else:
        print(generate(build_prompt(args.kind, **fields)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
