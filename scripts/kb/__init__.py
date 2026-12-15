"""Element Plus knowledge base: component and design-guide sidebars.

默认读取本技能目录的 config.json，相对路径以配置文件所在目录为基准。
默认 data/element-plus.qdrant、element_plus_docs。组件解析、context_hash、
fetch-update 和无结果的 Context7 提示归本技能，提示本身不访问外部服务。

入口：在技能根目录运行 python3 -m scripts.kb.cli --help；用子命令后的 --config 指定配置。
共享层只接收字符串、列表或向量，返回 ID、分值或普通数据，不读取配置或数据库。
本地适配器保留原函数名和写入规则，不导入其他技能，也不自动切换知识库。

维护：在 flutter-dev 更新 _shared.py 版本及 tests/test_shared_core.py 的 SHA-256；
核对本地修改后，把这两个文件按同一版本分发给 hap-dev 和 element-dev。
每个仓独立运行 python3 -m unittest scripts.kb.tests.test_shared_core，
再运行 python3 -m pytest scripts/kb/tests 验证平台差异。无需重建旧库。
"""
