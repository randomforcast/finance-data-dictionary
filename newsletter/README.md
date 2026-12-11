# Monthly email: "New this month"

Free plan of [Kit](https://kit.com) (up to 10,000 subscribers). The sign-up form is the `#news` page of the site
(`renderNews` in `public/index.html`); it posts straight to Kit, so no subscriber data touches this repo or the D1 database.

## Setup (once)
1. Kit account, owned and signed in by the site owner. Sending address: a dedicated address, never the owner's personal one.
2. Kit form "Finance Research Data Dictionary monthly":
   - Settings → Incentive → **Send incentive email ON** (this is the double opt-in confirmation; unconfirmed addresses get nothing).
   - Copy the form id from Embed → HTML (`https://app.kit.com/forms/<id>/subscriptions`) into `NEWS.form` in `public/index.html`.
3. Email footer: Kit's own postal address (Kit's free option), not a home address. Kit adds the unsubscribe link to every email.

## Each month (part of the monthly maintenance run)
1. After the catalogue update is merged: `python3 scripts/build_newsletter.py` → `newsletter/drafts/YYYY-MM.md`.
   First issue: `python3 scripts/build_newsletter.py --since <commit of the previous month's catalogue>`.
2. Edit the draft if needed (trim to the ~10 best new entries if the list is long) and send it to the owner for approval.
3. **Only after the owner approves**: paste it into Kit → Broadcasts (subject line = first line of the draft), send to all confirmed subscribers.
4. `git rev-parse HEAD > newsletter/last_issue.txt`, commit the draft and the file.

Skip the issue in a month with nothing new.
