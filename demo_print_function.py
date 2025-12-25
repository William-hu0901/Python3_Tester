"""
Python 3.0 print函数演示
此脚本演示Python 3.0中print函数的功能
"""

def demonstrate_print_function():
    """演示Python 3.0 print函数的各种功能"""
    print("=== Python 3.0 Print函数演示 ===")
    print()
    
    # 1. 基本用法
    print("1. 基本用法:")
    print("Hello", "World")
    print()
    
    # 2. 使用sep参数
    print("2. 使用sep参数:")
    print("Python", "3.0", "Features", sep="-")
    print()
    
    # 3. 使用end参数
    print("3. 使用end参数:")
    print("Hello", end=" ")
    print("World!")
    print()
    
    # 4. 使用file参数重定向到文件
    print("4. 使用file参数:")
    import io
    buffer = io.StringIO()
    print("这将被写入缓冲区而不是控制台", file=buffer)
    buffered_content = buffer.getvalue()
    print("从缓冲区读取的内容:", repr(buffered_content.strip()))
    print()
    
    # 5. 使用flush参数
    print("5. 使用flush参数:")
    import sys
    print("这会立即刷新输出缓冲区", flush=True)
    print()
    
    # 6. 比较Python 2和Python 3的差异
    print("6. Python 3.0中print是函数，不是语句:")
    print("这意味着我们可以:")
    
    # 6a. 将print赋值给变量
    my_print = print
    my_print("  - 将print赋值给变量并调用")
    
    # 6b. 作为参数传递
    def call_with_print(func):
        func("  - 作为参数传递给其他函数")
    
    call_with_print(print)
    
    # 6c. 使用关键字参数
    print("  - 使用关键字参数进行高级格式化")
    
    print()
    print("=== 演示完成 ===")


def compare_with_old_style():
    """对比Python 2风格（如果可能的话）"""
    print("=== Print函数功能对比 ===")
    
    # 在Python 3中，我们只能使用print()函数
    print("Python 3.0+ 中的正确用法:")
    print("  print('Hello World')  # 这是函数调用")
    
    print()
    print("Python 2 中的语句用法（现在不可用）:")
    print("  print 'Hello World'   # 这在Python 3中会报错")
    
    # 演示错误
    try:
        # 这在Python 3中会产生语法错误，所以不实际执行
        print("  Python 3中不再支持print作为语句")
    except:
        pass
    
    print()


if __name__ == "__main__":
    print("Python 3.0 Print函数功能演示")
    print("Python版本:", __import__('sys').version)
    print()
    
    demonstrate_print_function()
    print()
    compare_with_old_style()
    
    # 最后显示一些实际的print示例
    print("实际的Print函数调用示例:")
    print("print('Hello')")
    print('Hello')
    
    print("print('Hello', 'World', sep='-')")
    print('Hello', 'World', sep='-')
    
    print("print('Hello', end=' | '); print('World')")
    print('Hello', end=' | ')
    print('World')