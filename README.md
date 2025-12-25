# Python 3.13 新功能测试项目

本项目包含对从Python 3.0到Python 3.13主要新功能的测试用例，验证了以下新特性：

## 主要功能测试

### 1. 交互式解释器增强功能 (test_repl_enhancements.py)
- 多行编辑支持
- 颜色输出支持
- 历史记录功能
- 更好的代码粘贴支持
- 颜色化异常跟踪

### 2. locals()函数改进 (test_locals_enhancement.py)
- 允许修改返回的映射
- 为调试器提供更可靠的本地变量更新机制
- 在并发执行期间更可靠地更新局部变量

### 3. 错误消息改进 (test_error_improvements.py)
- 更清晰的错误提示
- 更好的异常跟踪信息
- 改进的语法错误消息
- 颜色化的异常输出

### 4. Free-Threaded模式（实验性）(test_free_threading.py)
- 无全局解释器锁（GIL）的多线程执行
- 并发线程执行能力
- 线程安全的改进

### 5. 类型系统改进 (test_typing_improvements.py)
- 类型参数默认值 (PEP 696)
- Self类型支持
- 增强的类型推断
- 更好的类型提示支持

### 6. Python 3.0功能 (test_python30_features.py)
- print函数取代print语句
- 整数除法行为改变
- Unicode字符串默认支持
- 字典视图对象

### 7. Python 3.1-3.5功能 (test_python31_35_features.py)
- decimal模块改进
- ordered dict
- concurrent.futures模块
- yield from语法
- async/await语法
- 类型提示

### 8. Python 3.6-3.9功能 (test_python36_39_features.py)
- f-string格式化
- 数据类
- 海象操作符
- 字典合并操作符
- 类型提示泛型

### 9. Python 3.10-3.12功能 (test_python310_312_features.py)
- 结构化模式匹配
- 类型参数语法
- 性能改进
- 更好的错误消息

## 测试文件说明

- [test_repl_enhancements.py](test_repl_enhancements.py) - 测试Python 3.13交互式解释器增强功能
- [test_locals_enhancement.py](test_locals_enhancement.py) - 测试Python 3.13 locals()函数改进
- [test_error_improvements.py](test_error_improvements.py) - 测试Python 3.13错误消息改进
- [test_free_threading.py](test_free_threading.py) - 测试Python 3.13 Free-Threaded功能（实验性）
- [test_typing_improvements.py](test_typing_improvements.py) - 测试Python 3.13类型系统改进
- [test_python30_features.py](test_python30_features.py) - 测试Python 3.0主要功能
- [test_python31_35_features.py](test_python31_35_features.py) - 测试Python 3.1-3.5主要功能
- [test_python36_39_features.py](test_python36_39_features.py) - 测试Python 3.6-3.9主要功能
- [test_python310_312_features.py](test_python310_312_features.py) - 测试Python 3.10-3.12主要功能

## 运行测试

要运行所有测试，请执行以下命令：

```bash
python -m unittest discover -s . -p "test_*.py" -v
```

或者单独运行特定测试文件：

```bash
python test_repl_enhancements.py
python test_locals_enhancement.py
python test_error_improvements.py
python test_free_threading.py
```

## 注意事项

- 这些测试针对Python 3.13的新功能设计
- 某些功能（如Free-Threaded模式）是实验性的，可能需要特殊构建的Python
- 颜色化输出功能需要在支持颜色的终端中运行才能完全体现效果

## 项目结构

```
PythonProject/
├── PythonTester.py
├── test_repl_enhancements.py
├── test_locals_enhancement.py
├── test_error_improvements.py
├── test_free_threading.py
├── test_typing_improvements.py
├── test_python30_features.py
├── test_python31_35_features.py
├── test_python36_39_features.py
├── test_python310_312_features.py
└── README.md
```