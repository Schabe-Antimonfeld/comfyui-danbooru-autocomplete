from core.search import search_tags


TAGS = [
    ("blue_archive", "blue archive", 3, 1000),
    ("blue_eyes", "blue eyes", 0, 900),
    ("dark_blue_hair", "dark blue hair", 0, 500),
    ("hakurei_reimu", "hakurei reimu", 4, 800),
    ("reimu", "reimu", 4, 700),
]


def test_search_prefix():
    result = search_tags(TAGS, "blue", 10)

    assert [x["raw"] for x in result] == [
        "blue_archive",
        "blue_eyes",
        "dark_blue_hair",
    ]


def test_search_format():
    result1 = search_tags(TAGS, "blue archive", 10)
    result2 = search_tags(TAGS, "blue_archive", 10)

    assert result1[0]["raw"] == "blue_archive"
    assert result1[0]["tag"] == "blue archive"
    assert result2[0]["raw"] == "blue_archive"
    assert result2[0]["tag"] == "blue archive"


def test_search_limit():
    result = search_tags(TAGS, "blue", 2)

    assert len(result) == 2
    assert [x["raw"] for x in result] == [
        "blue_archive",
        "blue_eyes",
    ]


def test_search_shape():
    result = search_tags(TAGS, "hakurei", 1)

    assert result == [
        {
            "tag": "hakurei reimu",
            "raw": "hakurei_reimu",
            "category": 4,
            "count": 800,
        }
    ]


def test_search_chinese():
    translations = {
        "blue_archive": "碧蓝档案",
        "blue_eyes": "蓝眼睛",
        "dark_blue_hair": "深蓝头发",
    }

    result = search_tags(TAGS, "蓝", 2, translations)

    assert [item["raw"] for item in result] == ["blue_eyes", "blue_archive"]
    assert result[0]["tag"] == "blue eyes"
    assert result[0]["zh"] == "蓝眼睛"
    assert search_tags(TAGS, "不存在", 10, translations) == []


def test_search_english_translation():
    result = search_tags(TAGS, "blue", 10, {"blue_eyes": "蓝眼睛"})

    assert [item["raw"] for item in result] == [
        "blue_archive", "blue_eyes", "dark_blue_hair",
    ]
    assert result[1]["zh"] == "蓝眼睛"
    assert result[1]["tag"] == "blue eyes"
    assert "zh" not in result[0]
