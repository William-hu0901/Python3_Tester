"""
Python 3.0 主要功能测试
此文件测试Python 3.0中引入的重要功能，这些功能奠定了现代Python的基础：
- print函数取代print语句
- 整数除法行为改变
- Unicode字符串默认支持
- 字典视图对象
- 旧式类的移除
这些功能使Python从2.x向3.x过渡，统一了字符串处理并改进了类型系统。
"""

import sys
import unittest
from unittest.mock import Mock, patch


class TestPython30Features(unittest.TestCase):
    """测试Python 3.0的主要功能"""

    def test_print_function(self):
        """测试print函数取代print语句 - Python 3.0核心变化"""
        # 验证print现在是一个函数而不是语句
        import io
        from contextlib import redirect_stdout
        
        # 使用print函数的特性：关键字参数
        f = io.StringIO()
        print("Hello", "World", sep=" ", end="", file=f)
        result = f.getvalue()
        
        self.assertEqual(result, "Hello World")
        
        # 测试print函数的flush参数
        f2 = io.StringIO()
        print("Test", file=f2, flush=True)
        result2 = f2.getvalue()
        
        self.assertEqual(result2.strip(), "Test")
        
        # 为了演示实际的print输出，我们额外调用一次print
        print("演示：这将实际打印到控制台 - Python 3.0的print函数工作正常")

    def test_integer_division(self):
        """测试整数除法行为改变 - Python 3.0重要变化"""
        # 在Python 3.0中，/执行真除法，//执行地板除法
        # 验证真除法
        result_true_div = 5 / 2
        self.assertEqual(result_true_div, 2.5)
        self.assertIsInstance(result_true_div, float)
        
        # 验证地板除法
        result_floor_div = 5 // 2
        self.assertEqual(result_floor_div, 2)
        self.assertIsInstance(result_floor_div, int)
        
        # 测试负数的地板除法
        result_neg_floor = -5 // 2
        self.assertEqual(result_neg_floor, -3)  # 地板除法向负无穷取整

    def test_unicode_strings_default(self):
        """测试默认Unicode字符串支持 - Python 3.0核心改进"""
        # 在Python 3.0中，所有字符串都是Unicode
        text = "Hello, 世界! 🐍"
        self.assertIsInstance(text, str)
        
        # 验证Unicode字符可以正常处理
        self.assertIn("世", text)
        self.assertIn("界", text)
        self.assertIn("🐍", text)
        
        # 测试字符串长度（应计算Unicode字符数）
        # 修复：使用正确的字符数计算
        self.assertEqual(len(text), 12)  # "Hello, 世界! 🐍" 实际字符数
        
        # 验证字符串编码和解码
        encoded = text.encode('utf-8')
        decoded = encoded.decode('utf-8')
        self.assertEqual(text, decoded)

    def test_dict_views_instead_of_lists(self):
        """测试字典方法返回视图而非列表 - Python 3.0内存效率改进"""
        sample_dict = {'a': 1, 'b': 2, 'c': 3}
        
        # keys(), values(), items()返回视图而不是列表
        keys_view = sample_dict.keys()
        values_view = sample_dict.values()
        items_view = sample_dict.items()
        
        # 验证返回的是视图对象
        from collections.abc import KeysView, ValuesView, ItemsView
        self.assertIsInstance(keys_view, KeysView)
        self.assertIsInstance(values_view, ValuesView)
        self.assertIsInstance(items_view, ItemsView)
        
        # 视图是动态的，反映字典的变化
        original_keys = set(keys_view)
        sample_dict['d'] = 4
        new_keys = set(keys_view)
        
        self.assertEqual(len(new_keys), len(original_keys) + 1)
        self.assertIn('d', new_keys)
        
        # 测试视图的集合操作
        other_dict = {'b': 20, 'c': 30, 'e': 5}
        common_keys = sample_dict.keys() & other_dict.keys()
        self.assertEqual(common_keys, {'b', 'c'})

    def test_no_old_style_classes(self):
        """测试旧式类的移除 - Python 3.0简化类系统"""
        # 在Python 3.0+中，所有类都是新式类，不需要显式继承object
        class NewStyleClass:
            def __init__(self, value):
                self.value = value
        
        obj = NewStyleClass(42)
        
        # 验证对象继承自object
        self.assertIsInstance(obj, object)
        self.assertTrue(hasattr(obj, '__class__'))
        
        # 验证MRO（方法解析顺序）可用
        mro = NewStyleClass.__mro__
        self.assertIn(object, mro)
        self.assertIn(NewStyleClass, mro)

    def test_range_returns_iterator(self):
        """测试range返回迭代器而非列表 - Python 3.0内存效率改进"""
        # range现在返回range对象，是迭代器
        r = range(5)
        
        # 验证range对象的类型
        self.assertIsInstance(r, range)
        
        # range对象是可迭代的
        result = list(r)
        self.assertEqual(result, [0, 1, 2, 3, 4])
        
        # range支持len
        self.assertEqual(len(range(10)), 10)
        
        # range支持索引
        self.assertEqual(range(5)[2], 2)
        
        # range是惰性的，不预先创建所有值
        large_range = range(1000000)
        # 这不会消耗大量内存

    def test_exception_syntax_changes(self):
        """测试异常语法变化 - Python 3.0使用as关键字"""
        # Python 3.0使用 "except Exception as e" 而不是 "except Exception, e"
        exception_caught = False
        
        try:
            raise ValueError("测试异常")
        except ValueError as e:
            exception_caught = True
            self.assertEqual(str(e), "测试异常")
        
        self.assertTrue(exception_caught)

    def test_bytes_and_string_distinction(self):
        """测试bytes和str的明确区分 - Python 3.0类型安全改进"""
        # 字符串
        text = "Hello"
        self.assertIsInstance(text, str)
        
        # 字节串
        binary_data = b"Hello"
        self.assertIsInstance(binary_data, bytes)
        
        # 不能直接连接字符串和字节串
        with self.assertRaises(TypeError):
            result = text + binary_data
        
        # 需要显式编码/解码
        encoded = text.encode('utf-8')
        decoded = binary_data.decode('utf-8')
        
        self.assertEqual(encoded, binary_data)
        self.assertEqual(decoded, text)

    def test_mock_with_python30_features(self):
        """使用Mock测试Python 3.0功能"""
        # 模拟一个使用Python 3.0特性的函数
        mock_file = Mock()
        mock_file.write.return_value = None
        
        # 使用print函数的file参数
        print("测试内容", file=mock_file)
        
        # 验证print函数正确调用了file对象的write方法
        mock_file.write.assert_called()
        
        # 测试整数除法
        calculator_mock = Mock()
        calculator_mock.divide.return_value = 2.5
        
        result = 5 / 2  # Python 3.0真除法
        calculator_mock.divide.assert_not_called()  # 不应调用mock
        
        self.assertEqual(result, 2.5)


class TestPython30Compatibility(unittest.TestCase):
    """测试Python 3.0兼容性相关功能"""

    def test_input_function(self):
        """测试input函数行为 - Python 3.0中从raw_input重命名"""
        # 在Python 3.0中，input()的行为等同于Python 2.x中的raw_input()
        # 由于无法实际测试用户输入，我们验证input的存在和基本特性
        self.assertTrue(hasattr(__builtins__, 'input') or 'input' in __builtins__)
        
        # 模拟input函数的调用
        with patch('builtins.input', return_value='test_input'):
            result = input("Enter value: ")
            self.assertEqual(result, 'test_input')

    def test_2to3_compatibility_patterns(self):
        """测试2to3转换工具处理的模式"""
        # 验证Python 3.0中已改变的模式
        # 1. 字典方法返回视图
        d = {'x': 1, 'y': 2}
        keys_list = list(d.keys())  # 如果需要列表，必须显式转换
        self.assertIsInstance(keys_list, list)
        self.assertIn('x', keys_list)
        
        # 2. 除法操作
        div_result = 7 / 3
        self.assertIsInstance(div_result, float)
        self.assertAlmostEqual(div_result, 2.333333333333333, places=10)
        
        # 3. 字符串类型
        unicode_str = "Python 3 String"
        byte_str = b"Python 3 Bytes"
        self.assertIsInstance(unicode_str, str)
        self.assertIsInstance(byte_str, bytes)


if __name__ == '__main__':
    print("测试Python 3.0主要功能")
    print("Python版本:", sys.version)
    unittest.main()