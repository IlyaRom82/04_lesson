import pytest
from string_utils import StringUtils

utils = StringUtils()


# --- Тесты capitalize ---
def test_capitalize_word():
    assert utils.capitalize("тест") == "Тест"


def test_capitalize_numbers_string():
    assert utils.capitalize("123") == "123"


def test_capitalize_date_string():
    assert utils.capitalize("04 апреля 2023") == "04 апреля 2023"


def test_capitalize_empty():
    assert utils.capitalize("") == ""


def test_capitalize_space():
    assert utils.capitalize(" skypro") == " skypro"


def test_capitalize_none():
    assert utils.capitalize(None) is None


# --- Тесты trim ---
def test_trim_with_spaces():
    assert utils.trim("   skypro   ") == "skypro"


def test_trim_word():
    assert utils.trim("  Тест  ") == "Тест"


def test_trim_date_string():
    assert utils.trim(" 04 апреля 2023 ") == "04 апреля 2023"


def test_trim_no_spaces():
    assert utils.trim("skypro") == "skypro"


def test_trim_only_spaces():
    assert utils.trim("    ") == ""


def test_trim_empty_string():
    assert utils.trim("") == ""


def test_trim_none():
    assert utils.trim(None) is None


# --- Тесты contains ---
def test_contains_true():
    assert utils.contains("SkyPro", "S") is True


def test_contains_false():
    assert utils.contains("SkyPro", "U") is False


def test_contains_word():
    assert utils.contains("Тест", "с") is True


def test_contains_numbers_string():
    assert utils.contains("123", "2") is True


def test_contains_date_string():
    assert utils.contains("04 апреля 2023", "апреля") is True


def test_contains_empty_string():
    assert utils.contains("", "a") is False


def test_contains_none_string():
    with pytest.raises(AttributeError):
        utils.contains(None, "a")


def test_contains_none_symbol():
    assert utils.contains("SkyPro", None) is False


# --- Тесты delete_symbol ---
def test_delete_symbol_normal():
    assert utils.delete_symbol("SkyPro", "k") == "SyPro"


def test_delete_symbol_word():
    assert utils.delete_symbol("ТестТест", "Тест") == ""


def test_delete_symbol_numbers():
    assert utils.delete_symbol("123123", "2") == "1313"


def test_delete_symbol_date_string():
    assert utils.delete_symbol("04 апреля 2023", " ") == "04апреля2023"


def test_delete_symbol_not_found():
    assert utils.delete_symbol("SkyPro", "X") == "SkyPro"


def test_delete_symbol_empty_string():
    assert utils.delete_symbol("", "a") == ""


def test_delete_symbol_none_string():
    assert utils.delete_symbol(None, "a") is None


def test_delete_symbol_none_symbol():
    assert utils.delete_symbol("SkyPro", None) == "SkyPro"


# --- Тесты to_list ---
def test_to_list_default():
    assert utils.to_list("a,b,c") == ["a", "b", "c"]


def test_to_list_custom_delimiter():
    assert utils.to_list("a;b;c", ";") == ["a", "b", "c"]


def test_to_list_word():
    assert (utils.to_list("Тест,123,04 апреля 2023")
            == ["Тест", "123", "04 апреля 2023"])


def test_to_list_empty_string():
    assert utils.to_list("") == [""]


def test_to_list_no_delimiter_found():
    assert utils.to_list("abc") == ["abc"]


def test_to_list_none():
    assert utils.to_list(None) == []


# --- Тесты starts_with ---
def test_starts_with_true():
    assert utils.starts_with("SkyPro", "Sky") is True


def test_starts_with_false():
    assert utils.starts_with("SkyPro", "Pro") is False


def test_starts_with_word():
    assert utils.starts_with("Тестирование", "Тест") is True


def test_starts_with_date_string():
    assert utils.starts_with("04 апреля 2023", "04") is True


def test_starts_with_empty_string():
    assert utils.starts_with("", "Sky") is False


def test_starts_with_none():
    assert utils.starts_with(None, "Sky") is False


# --- Тесты ends_with ---
def test_end_with_true():
    assert utils.ends_with("SkyPro", "Pro") is True


def test_end_with_false():
    assert utils.ends_with("SkyPro", "Sky") is False


def test_end_with_word():
    assert utils.ends_with("Тестирование", "вание") is True


def test_end_with_date_string():
    assert utils.ends_with("04 апреля 2023", "2023") is True


def test_end_with_empty_string():
    assert utils.ends_with("", "Sky") is False


def test_end_with_none():
    assert utils.ends_with(None, "Sky") is False


# --- Тесты is_empty ---
def test_is_empty_true_for_empty_string():
    assert utils.is_empty("") is True


def test_is_empty_false_for_non_empty():
    assert utils.is_empty("SkyPro") is False


def test_is_empty_true_for_none():
    assert utils.is_empty(None) is True


def test_is_empty_space():
    assert utils.is_empty("   ") is True


# --- Тесты list_to_string ---
def test_list_to_string_default():
    assert utils.list_to_string(["a", "b", "c"]) == "a,b,c"


def test_list_to_string_custom_delimiter():
    assert utils.list_to_string(["a", "b", "c"], ";") == "a;b;c"


def test_list_to_string_with_numbers():
    assert utils.list_to_string([1, 2, 3]) == "1,2,3"


def test_list_to_string_with_words_and_date():
    assert (utils.list_to_string(["Тест", "123", "04 апреля 2023"])
            == "Тест,123,04 апреля 2023")


def test_list_to_string_empty_list():
    assert utils.list_to_string([]) == ""


def test_list_to_string_none():
    assert utils.list_to_string(None) == ""
