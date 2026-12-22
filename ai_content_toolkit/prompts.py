"""Prompt builders and offline templates for each content type."""

from __future__ import annotations


def build_prompt(kind: str, **fields: str) -> str:
    """Return an AI prompt for the given content kind."""
    if kind == "product":
        return (
            f"Write a benefit-led product description for '{fields['name']}' "
            f"aimed at {fields.get('audience', 'general customers')}. "
            f"Price: {fields.get('price', 'not specified')}. "
            "Include a title, a 2-line short description, 5 bullet points "
            "(benefit first, feature as proof) and a short FAQ. "
            "Never invent specs, certifications or sales numbers."
        )
    if kind == "caption":
        return (
            f"Write 5 social media captions about '{fields['topic']}' for "
            f"{fields.get('business', 'a small business')}. Start each with a "
            "strong hook, end with one call to action, and add 8-12 relevant "
            "hashtags. No generic filler."
        )
    if kind == "seo-outline":
        return (
            f"Create an SEO blog outline targeting the keyword "
            f"'{fields['keyword']}'. Identify the search intent, propose a "
            "title under 60 characters, a meta description under 155 "
            "characters, H2/H3 headings, and 4 FAQ questions."
        )
    if kind == "whatsapp":
        return (
            "Draft a ready-to-send WhatsApp sales reply. Customer message: "
            f"\"{fields['customer_message']}\". Confirmed price: "
            f"{fields.get('price', 'not specified')}. Reply in the customer's "
            "language (English or Roman Urdu), answer in the first two lines, "
            "never invent discounts or delivery promises, and end with one "
            "easy next step. Under 90 words."
        )
    if kind == "invoice-reminder":
        return (
            f"Write a polite payment reminder to {fields['client']} for "
            f"{fields['amount']}, now {fields.get('days_overdue', 'a few')} "
            "days overdue. Assume an honest oversight, restate the amount, "
            "make paying easy, and keep it under 120 words."
        )
    raise ValueError(f"Unknown content kind: {kind}")


def offline_template(kind: str, **fields: str) -> str:
    """Return a useful template draft when no AI API key is available."""
    if kind == "product":
        name = fields["name"]
        audience = fields.get("audience", "everyday customers")
        price = fields.get("price", "contact us for price")
        return (
            f"# {name}\n\n"
            f"Made for {audience} who want quality without overpaying.\n\n"
            f"- Designed for daily use by {audience}\n"
            "- Quality-checked before dispatch\n"
            "- Easy ordering through WhatsApp\n"
            f"- Price: {price}\n\n"
            "Order today — message us to confirm availability and delivery."
        )
    if kind == "caption":
        topic = fields["topic"]
        business = fields.get("business", "our store")
        return (
            f"{topic} is here at {business}! 🎉\n\n"
            "Quality you can trust, prices you'll love. "
            "DM us or message on WhatsApp to order.\n\n"
            "#Sale #SmallBusiness #ShopLocal #OnlineShopping"
        )
    if kind == "seo-outline":
        keyword = fields["keyword"]
        return (
            f"# {keyword.title()}: Complete Guide\n\n"
            f"Meta: Everything you need to know about {keyword} — honest "
            "advice, prices and buying tips.\n\n"
            "## What to look for\n## Top options compared\n"
            "## Prices and where to buy\n## Common mistakes to avoid\n"
            "## FAQ\n"
        )
    if kind == "whatsapp":
        price = fields.get("price", "confirm kar ke batata hoon")
        return (
            "Assalam-o-Alaikum! Shukriya message karne ke liye. "
            f"Is ki price {price} hai. "
            "Order confirm karne ke liye apna naam, address aur phone "
            "number bhej dein."
        )
    if kind == "invoice-reminder":
        return (
            f"Assalam-o-Alaikum {fields['client']}, umeed hai aap khairiyat "
            f"se honge. {fields['amount']} ki payment "
            f"{fields.get('days_overdue', 'kuch')} din se pending hai. "
            "Meherbani kar ke payment confirm kar dein, ya invoice dobara "
            "bhej doon? Shukriya!"
        )
    raise ValueError(f"Unknown content kind: {kind}")
