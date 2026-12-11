from lmxml import dumps


# ---------------------------------------------------------------------------
# PRIMITIVES
# ---------------------------------------------------------------------------

def test_top_level_string():
    assert dumps("hello") == "hello"


def test_top_level_int():
    assert dumps(42) == "42"


def test_top_level_float():
    assert dumps(3.14) == "3.14"


def test_top_level_boolean_true():
    assert dumps(True) == "True"


def test_top_level_boolean_false():
    assert dumps(False) == "False"


def test_simple_string_value():
    data = {"x": "abc"}
    expected = "<x>abc</x>"
    assert dumps(data) == expected


def test_simple_int_value():
    data = {"x": 123}
    expected = "<x>123</x>"
    assert dumps(data) == expected


def test_simple_float_value():
    data = {"x": 1.5}
    expected = "<x>1.5</x>"
    assert dumps(data) == expected


def test_simple_boolean_value():
    data = {"x": True}
    expected = "<x>True</x>"
    assert dumps(data) == expected


def test_multiline_string_value():
    data = {"x": {"y": "abc\ndef"}}
    expected = (
        "<x>\n"
        "  <y>\n"
        "abc\n"
        "def\n"
        "  </y>\n"
        "</x>"
    )
    assert dumps(data) == expected


def test_multiline_string_as_list_item():
    data = {"x": ["a\nb"]}
    expected = (
        "<x>\n"
        "  <list>\n"
        "    <item index=\"0\">\n"
        "a\n"
        "b\n"
        "    </item>\n"
        "  </list>\n"
        "</x>"
    )
    assert dumps(data) == expected


# ---------------------------------------------------------------------------
# DICTS
# ---------------------------------------------------------------------------

def test_flat_dict():
    data = {"a": 1, "b": 2}
    expected = (
        "<a>1</a>\n"
        "<b>2</b>"
    )
    assert dumps(data) == expected


def test_nested_dict():
    data = {"a": {"b": {"c": 1}}}
    expected = (
        "<a>\n"
        "  <b>\n"
        "    <c>1</c>\n"
        "  </b>\n"
        "</a>"
    )
    assert dumps(data) == expected


def test_nested_dict_with_float_and_bool():
    data = {"a": {"b": {"c": 1.25, "d": False}}}
    expected = (
        "<a>\n"
        "  <b>\n"
        "    <c>1.25</c>\n"
        "    <d>False</d>\n"
        "  </b>\n"
        "</a>"
    )
    assert dumps(data) == expected


def test_empty_dict_value():
    data = {"x": {}}
    expected = (
        "<x>\n"
        "</x>"
    )
    assert dumps(data) == expected


# ---------------------------------------------------------------------------
# LISTS
# ---------------------------------------------------------------------------

def test_top_level_list_of_primitives():
    data = ["a", "b"]
    expected = (
        "<list>\n"
        "- a\n"
        "- b\n"
        "</list>"
    )
    assert dumps(data) == expected


def test_top_level_list_single_element():
    data = ["x"]
    expected = (
        "<list>\n"
        "- x\n"
        "</list>"
    )
    assert dumps(data) == expected


def test_top_level_list_with_float_and_bool():
    data = [1.0, False]
    expected = (
        "<list>\n"
        "- 1.0\n"
        "- False\n"
        "</list>"
    )
    assert dumps(data) == expected


def test_nested_list_in_dict():
    data = {"x": ["a", "b"]}
    expected = (
        "<x>\n"
        "  <list>\n"
        "- a\n"
        "- b\n"
        "  </list>\n"
        "</x>"
    )
    assert dumps(data) == expected


def test_list_of_dicts():
    data = {"x": [{"a": 1}, {"b": 2}]}
    expected = (
        "<x>\n"
        "  <list>\n"
        "    <a index=\"0\">1</a>\n"
        "    <b index=\"1\">2</b>\n"
        "  </list>\n"
        "</x>"
    )
    assert dumps(data) == expected


def test_list_of_dicts_with_float_and_bool():
    data = {"x": [{"a": 1.1}, {"b": True}]}
    expected = (
        "<x>\n"
        "  <list>\n"
        "    <a index=\"0\">1.1</a>\n"
        "    <b index=\"1\">True</b>\n"
        "  </list>\n"
        "</x>"
    )
    assert dumps(data) == expected


def test_top_level_list_of_single_key_dicts():
    data = [{"a": 1}, {"b": 2}]
    expected = (
        "<list>\n"
        "    <a index=\"0\">1</a>\n"
        "    <b index=\"1\">2</b>\n"
        "</list>"
    )
    assert dumps(data) == expected


def test_list_of_single_key_dicts_mixed_with_primitive_is_bulleted():
    data = {"x": [{"a": 1}, "b"]}
    expected = (
        "<x>\n"
        "  <list>\n"
        "- <a>1</a>\n"
        "- b\n"
        "  </list>\n"
        "</x>"
    )
    assert dumps(data) == expected


def test_list_of_single_key_dicts_falls_back_when_one_is_multiline():
    data = {"x": [{"a": 1}, {"b": "c\nd"}]}
    expected = (
        "<x>\n"
        "  <list>\n"
        "    <item index=\"0\">\n"
        "      <a>1</a>\n"
        "    </item>\n"
        "    <item index=\"1\">\n"
        "      <b>\n"
        "c\n"
        "d\n"
        "      </b>\n"
        "    </item>\n"
        "  </list>\n"
        "</x>"
    )
    assert dumps(data) == expected


def test_list_of_single_key_dict_with_dict_value_falls_back():
    data = {"x": [{"a": {"b": 1}}]}
    expected = (
        "<x>\n"
        "  <list>\n"
        "    <item index=\"0\">\n"
        "      <a>\n"
        "        <b>1</b>\n"
        "      </a>\n"
        "    </item>\n"
        "  </list>\n"
        "</x>"
    )
    assert dumps(data) == expected


def test_list_of_lists():
    data = {"x": [[1, 2]]}
    expected = (
        "<x>\n"
        "  <list>\n"
        "    <item index=\"0\">\n"
        "      <list>\n"
        "- 1\n"
        "- 2\n"
        "      </list>\n"
        "    </item>\n"
        "  </list>\n"
        "</x>"
    )
    assert dumps(data) == expected


def test_list_with_mixed_primitives_is_bulleted():
    data = {"x": ["a", 1, True, 1.5]}
    expected = (
        "<x>\n"
        "  <list>\n"
        "- a\n"
        "- 1\n"
        "- True\n"
        "- 1.5\n"
        "  </list>\n"
        "</x>"
    )
    assert dumps(data) == expected


def test_list_falls_back_when_one_item_is_multiline():
    data = {"x": ["a", "b\nc"]}
    expected = (
        "<x>\n"
        "  <list>\n"
        "    <item index=\"0\">a</item>\n"
        "    <item index=\"1\">\n"
        "b\n"
        "c\n"
        "    </item>\n"
        "  </list>\n"
        "</x>"
    )
    assert dumps(data) == expected


def test_list_falls_back_for_multi_child_dict():
    data = {"x": [{"a": 1, "b": 2}]}
    expected = (
        "<x>\n"
        "  <list>\n"
        "    <item index=\"0\">\n"
        "      <a>1</a>\n"
        "      <b>2</b>\n"
        "    </item>\n"
        "  </list>\n"
        "</x>"
    )
    assert dumps(data) == expected


def test_list_of_empty_dicts_falls_back():
    data = {"x": [{}]}
    expected = (
        "<x>\n"
        "  <list>\n"
        "    <item index=\"0\">\n"
        "    </item>\n"
        "  </list>\n"
        "</x>"
    )
    assert dumps(data) == expected


def test_empty_list_value():
    data = {"x": []}
    expected = (
        "<x>\n"
        "  <list>\n"
        "  </list>\n"
        "</x>"
    )
    assert dumps(data) == expected


# ---------------------------------------------------------------------------
# MIXED / COMPLEX STRUCTURES
# ---------------------------------------------------------------------------

def test_complex_mixed_structure():
    data = {
        "a": 1,
        "b": {
            "c": ["x", {"y": "z"}],
            "d": "end",
        },
    }
    expected = (
        "<a>1</a>\n"
        "<b>\n"
        "  <c>\n"
        "    <list>\n"
        "- x\n"
        "- <y>z</y>\n"
        "    </list>\n"
        "  </c>\n"
        "  <d>end</d>\n"
        "</b>"
    )
    assert dumps(data) == expected


def test_complex_structure_with_float_and_bool():
    data = {
        "a": 1.0,
        "b": [
            True,
            {"c": False},
        ],
    }
    expected = (
        "<a>1.0</a>\n"
        "<b>\n"
        "  <list>\n"
        "- True\n"
        "- <c>False</c>\n"
        "  </list>\n"
        "</b>"
    )
    assert dumps(data) == expected


def test_deep_multiline_in_list_of_dicts():
    data = [{"x": "a\nb"}]
    expected = (
        "<list>\n"
        "    <item index=\"0\">\n"
        "    <x>\n"
        "a\n"
        "b\n"
        "    </x>\n"
        "    </item>\n"
        "</list>"
    )
    assert dumps(data) == expected


# ---------------------------------------------------------------------------
# STABILITY / DETERMINISM
# ---------------------------------------------------------------------------

def test_output_is_deterministic():
    data = {"x": ["a", "b", {"c": 1.0, "d": True}]}
    out1 = dumps(data)
    out2 = dumps(data)
    assert out1 == out2
