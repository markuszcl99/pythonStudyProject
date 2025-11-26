print("Hello, World!")

## 格式化输出
name = "markus"
age = 18
# 错误写法 会输出 我的名字：%s，我的年龄：%d markus 18
# print("我的名字：%s，我的年龄：%d", name, age)

# 正确写法
print("我的名字：%s，我的年龄：%d" % (name, age))
# 或者
print(f"我的名字：{name}，我的年龄：{age}")
