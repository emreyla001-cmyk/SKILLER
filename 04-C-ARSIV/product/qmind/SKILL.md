---
name: qmind
description: >-
  QMind bilgi tabanında kanıt arar, Notebook ve Source gezer, metin veya HTTPS bağlantısı ve dosya
  içe aktarır. QMind, bilgi tabanı arama ya da kaynak düzenleme istendiğinde kullan.
---

# QMind 知识库

`qoder-qmind` 提供以下知识库工具，工具名在会话里是
`plugin:qoder-qmind:qoder-qmind` 命名空间下的 `retrieve`、`list_notebooks`、
`list_sources`、`get_source`、`read_source`、`add_source`。

## 使用顺序

1. 检索前调用 `list_notebooks`，按 `totalSize` 读取完整分页；结果是当前会话可访问的 Notebook，
   `preferred: true` 表示关联当前 workspace。保留每库的 `summary`、`topics`（overview）。
2. 按 `retrievalSelection.maxTargets` 控制单次目标数（当前为 5）。库数量达到该阈值时，结合问题与
   overview 选择最相关的至多 5 库；不足阈值时可把相关库一次提交。overview 缺失时使用 title、
   description 辅助判断，仍无法判断才向用户澄清。优先考虑相关的 workspace 库，不必凑满 5 库。
   用 `retrieve` 提交 `targets: [{ notebookId, sourceIds? }]`；偏好由宿主自动注入，无需传 preference。
   单库也可用 `notebookId` 与可选 `sourceIds` 简写。`topK` 是联合召回预算，`maxResults` 是全局结果上限。
   按返回的 notebookId、sourceId、chunkId 引用证据；需要清单时用 `list_sources`。
   首次证据不足时，针对缺失信息改写 query 或换入尚未检索的相关库；不把全部库机械分批遍历。
3. `get_source` 读元数据与状态，`read_source` 读正文切片。Source 状态是 `pending` 或
   `processing` 时正文还没准备好，不要重试到超时，如实告知用户当前状态。
4. `add_source` 支持文本、HTTPS URL 与本地文件三种形态。本地文件使用用户提供或明确确认的
   路径；只要 MCP 进程可读，就交给 QMind 接口处理。路径不存在或不可读时返回 `invalid_input`，
   格式、大小、配额与账号权限以 QMind Client/API 响应为准。

## 边界

- 工具参数里不指定 Notebook 时，只会使用配置里的默认 Notebook；没有默认值时返回
  `selection_required`，此时先按上述发现与选库流程确定目标。
- `unauthenticated` 表示 QMind 登录态缺失，`permission_denied` 表示当前账号没有接口要求的权限；
  这两种都不是原样重试能解决的问题，应把处置方式告诉用户。
- 工具结果本身就是有界的：列表分页、正文按切片返回。发现阶段应读全 Notebook 列表；正文只读取回答所需的切片。
