class StringProcessor:
    """生产级字符串处理工具类"""

    @staticmethod
    def first_unique_char(s: str) -> int:
        """返回第一个不重复字符的索引"""
        from collections import OrderedDict

        # 使用OrderedDict保持插入顺序
        char_count = OrderedDict()

        for char in s:
            char_count[char] = char_count.get(char, 0) + 1

        for idx, char in enumerate(s):
            if char_count[char] == 1:
                return idx

        return -1

    @staticmethod
    def all_unique_chars(s: str) -> list[int]:
        """返回所有唯一字符的索引"""
        from collections import Counter
        counter = Counter(s)
        return [i for i, char in enumerate(s) if counter[char] == 1]

    @staticmethod
    def most_common_char(s: str) -> tuple:
        """返回出现频率最高的字符及其次数"""
        from collections import Counter
        if not s:
            return ('', 0)

        counter = Counter(s)
        char, count = counter.most_common(1)[0]
        return (char, count)

    @staticmethod
    def is_valid_parentheses(s: str) -> bool:
        """验证括号是否有效（经典面试题）"""
        stack = []
        mapping = {')': '(', ']': '[', '}': '{'}

        for char in s:
            if char in mapping.values():  # 左括号
                stack.append(char)
            elif char in mapping:  # 右括号
                if not stack or stack[-1] != mapping[char]:
                    return False
                stack.pop()

        return len(stack) == 0


# 测试
processor = StringProcessor()
test_str = "leetcode"

print(f"第一个唯一字符索引: {processor.first_unique_char(test_str)}")
print(f"所有唯一字符索引: {processor.all_unique_chars(test_str)}")
print(f"最常见字符: {processor.most_common_char(test_str)}")
print(f"括号验证 '()[]{{}}': {processor.is_valid_parentheses('()[]{}')}")
