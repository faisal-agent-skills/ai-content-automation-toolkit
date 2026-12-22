# AI Content Automation Toolkit

A free, beginner-friendly **Python AI content generator** for freelancers and small businesses. Generate product descriptions, social media captions, SEO blog outlines, WhatsApp sales messages and invoice reminders from your terminal — with your own AI API key, or offline in template mode with no key at all.

## Features

- 5 business content generators: `product`, `caption`, `seo-outline`, `whatsapp`, `invoice-reminder`
- Works with any **OpenAI-compatible API** (OpenAI, OpenRouter, Groq, local servers, and more)
- **Offline template mode** — useful drafts with zero API cost when no key is set
- Zero dependencies: pure Python 3.10+ standard library
- English and Roman Urdu friendly prompts

## Quick start

```bash
git clone https://github.com/faisal-agent-skills/ai-content-automation-toolkit.git
cd ai-content-automation-toolkit

# Offline mode (no API key needed)
python -m ai_content_toolkit product --name "Leather Jacket" --audience "young men" --price "Rs 4,500"

# AI mode (bring your own key)
export AI_API_KEY="your-key"
export AI_BASE_URL="https://api.openai.com/v1"   # optional, this is the default
export AI_MODEL="gpt-4o-mini"                     # optional
python -m ai_content_toolkit caption --topic "winter sale" --business "clothing store in Lahore"
```

## Commands

| Command | Example |
|---|---|
| `product` | `python -m ai_content_toolkit product --name "Wireless Earbuds" --audience "students"` |
| `caption` | `python -m ai_content_toolkit caption --topic "Eid offer" --business "boutique"` |
| `seo-outline` | `python -m ai_content_toolkit seo-outline --keyword "best budget phone in Pakistan"` |
| `whatsapp` | `python -m ai_content_toolkit whatsapp --customer-message "price kya hai?" --price "Rs 2,999"` |
| `invoice-reminder` | `python -m ai_content_toolkit invoice-reminder --client "Ali" --amount "Rs 50,000" --days-overdue 7` |

Add `--offline` to any command to force template mode.

## Roadmap

- [ ] Bulk generation from a CSV of products
- [ ] Urdu (script) output option
- [ ] Save outputs to Markdown files
- [ ] Image-prompt generator for product photos

## Support & custom work

If this toolkit saves you time, consider sponsoring the project on GitHub. Want it customised for your shop or agency (your products, your tone, your language)? Open an issue.

## License

MIT — free for personal and commercial use. See [LICENSE](LICENSE).
