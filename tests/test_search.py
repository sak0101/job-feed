from jobfeed.feed import load, search, fresher_feed, dedupe


def test_search_city_and_role_case_insensitive_newest_first():
    res = search(load(), city="pune", role_contains="ANALYST")
    assert res
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in res)
    dates = [j["posted_on"] for j in res]
    assert dates == sorted(dates, reverse=True)


def test_search_city_alias():
    jobs = load()
    assert search(jobs, city="Bangalore") == search(jobs, city="Bengaluru")


def test_search_fresher_only_flag():
    jobs = load()
    assert len(search(jobs, fresher_only=False)) > len(search(jobs))


def test_different_posts_same_title_are_kept():
    a = {"company": "X", "title": "Data Analyst", "city": "Pune", "url": "https://x/1"}
    b = {"company": "X", "title": "Data Analyst", "city": "Pune", "url": "https://x/2"}
    assert len(dedupe([a, b])) == 2


def test_feed_has_no_duplicate_links():
    urls = [j["url"].split("?")[0] for j in fresher_feed(load())]
    assert len(urls) == len(set(urls))
