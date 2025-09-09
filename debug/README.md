# 内部调试 main 函数

debug/main 函数是为了实现单步调试, 以避免频繁的部署, 提升开发效率。

## 调试方法

创建本地 Python 虚拟环境, 在 requirements.txt 添加依赖, 并且执行以下命令安装依赖

```bash
# 创建本地 Python 虚拟环境, 如果通过 IDE GUI 工具创建过则跳过
uv venv

# 安装依赖
uv pip install -r requirements.txt
```

然后启动 debug/main.py 的 __name__ 函数入口即可.

> main.py 仅用于调试, 在部署好的服务中并不会执行


