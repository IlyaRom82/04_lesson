class StringUtils:
    """
    Класс с полезными утилитами для обработки и анализа строк
    """

    def capitalize(self, string: str) -> str:
        """
        Делает первую букву строки заглавной.
        """
        if string is None:
            return None
        return string.capitalize()

    def trim(self, string: str) -> str:
        """
        Удаляет пробелы в начале и конце строки.
        """
        if string is None:
            return None
        return string.strip()

    def contains(self, string: str, symbol: str) -> bool:
        """
        Проверяет, содержит ли строка символ или подстроку.
        """
        if string is None:
            raise AttributeError("Аргумент string не может быть None")
        if symbol is None:
            return False
        return symbol in string

    def delete_symbol(self, string: str, symbol: str) -> str:
        """
        Удаляет все вхождения символа или подстроки из строки.
        """
        if string is None or symbol is None:
            return string
        return string.replace(symbol, "")

    def to_list(self, string: str, delimiter: str = ",") -> list:
        """
        Разделяет строку на список по разделителю.
        """
        if string is None:
            return []
        if delimiter is None:
            delimiter = ","
        return string.split(delimiter)

    def starts_with(self, string: str, prefix: str) -> bool:
        """
        Проверяет, начинается ли строка с префикса.
        """
        if string is None or prefix is None:
            return False
        return string.startswith(prefix)

    def ends_with(self, string: str, suffix: str) -> bool:
        """
        Проверяет, заканчивается ли строка на суффикс.
        """
        if string is None or suffix is None:
            return False
        return string.endswith(suffix)

    def is_empty(self, string: str) -> bool:
        """
        Проверяет, пустая ли строка.
        """
        if string is None:
            return True
        return string.strip() == ""

    def list_to_string(self, items: list, delimiter: str = ",") -> str:
        """
        Преобразует список в строку через разделитель.
        """
        if items is None:
            return ""
        if delimiter is None:
            delimiter = ","
        return delimiter.join(map(str, items))
