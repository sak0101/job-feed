# NOTES
- **Broke:** `min_years` took the *last* number ("0-2 yrs" -> 2), so "0-2"/"1-3" posts were dropped. Now takes the smallest.
- **Broke:** city aliases were case-sensitive ("Bangalore", "PUNE" missed). Lookup now uses the lower-cased, trimmed name.
- **Broke:** `dedupe` keyed on raw company/title/city, so case and `?utm_source=` copies (J301-J325) slipped through.
- **Hidden bug:** that key also merged *different* jobs (same title+company+city, different URL); a "5+ years" post could hide a real fresher post (J059 hid J223).
- **Changed:** dedupe key = lower-cased company + title + normalized city + URL without utm_* params. Fresher feed: 132 -> 206 posts.
- **Added:** `search(jobs, city, role_contains, fresher_only)`, served by `app.py` as `GET /jobs?city=Pune&q=analyst` (stdlib only, newest first).
- **Threw away:** the `"navi mumbai" -> "Mumbai"` alias (separate city, caused false duplicates) and the cwd-relative data path.
- **Left alone:** rows like "Senior Software Engineer / Fresher"; the feed trusts the experience field.
- **Tests:** original 3 pass unchanged; added `tests/test_search.py` (5 tests).
