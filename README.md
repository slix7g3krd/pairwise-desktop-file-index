# pairwise-desktop-file-index

## 领域

应用开发

## 主题

本地文件搜索索引

## 说明

检索按预建、新增按监听、构建按低优先级。

## 目录

- `desktop/__init__.py`
- `desktop/fileindex.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_fileindex.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
