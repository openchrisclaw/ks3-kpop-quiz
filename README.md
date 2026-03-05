# KS3 Galaxy Quiz (K-Pop Edition)

A neon-styled revision stage for UK Key Stage 3 (Year 7) learners. Each visitor enters their name, answers ten questions (two per subject across English, maths, science, history, and geography), and instantly sees a score while Chris receives the full response sheet by email.

## Features

- **500-question vault**: 100 curated/prompts per subject, mixed randomly at runtime.
- **Balanced quiz sets**: Every attempt pulls 2 questions from each subject so all disciplines stay in rotation.
- **Multiple choice + short answers**: Core facts plus free-response items for numeracy, grammar, dates, and capitals.
- **Auto email to Chris**: Uses [FormSubmit](https://formsubmit.co/) to send the learner name, score, and detailed answers to `chris.haynes@gmail.com`.
- **K-pop stage styling**: Gradient glow, debut-inspired copy, and responsive layout that works great on tablets/phones.

## Local development

```bash
# (optional) install serve for local preview
npm install --global serve

# re-generate the 500-question bank if you change scripts
npm run generate:questions

# preview
serve .
```

### Scripts

- `npm run generate:questions` – rebuilds `js/question-bank.js` from the Python script in `scripts/`.

## Email delivery notes

This project posts quiz summaries to FormSubmit. The first time Chris receives an email from `formsubmit.co`, he must verify the address so subsequent submissions flow automatically. If you need to change the destination, edit `FORM_ENDPOINT` inside `js/email.js`.

## Deployment (GitHub Pages)

1. Commit/push `main` to GitHub.
2. In the repo settings → **Pages**, choose branch `main`, folder `/ (root)`.
3. Wait for the GitHub Pages action to finish, then share the URL (e.g., `https://<user>.github.io/ks3-kpop-quiz/`).

## Tech stack

- Zero build, vanilla HTML/CSS/JS
- Python helper for deterministic question generation
- FormSubmit for lightweight email sending

---

💡 Tip: keep the question generator script as the single source of truth so tweaks to prompts stay consistent across 100-per-subject libraries.
