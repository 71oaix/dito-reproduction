# DITO 复现

本项目复现论文 DITO；当前为 M1 人工环境数据契约。详见 `M0-论文规格.md` 与 `M0-M1-审查说明.md`。不包含论文 PDF。

Windows PowerShell: `python -m venv .venv`，然后 `.\.venv\Scripts\python -m pip install -r requirements.txt`，以 `.\.venv\Scripts\python -m pytest -q` 运行测试。Gurobi 需单独验证许可；不可用时不得静默换求解器。
