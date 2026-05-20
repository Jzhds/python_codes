# 实时新闻搜索平台（MVP）

这是一个从 0 到 1 的可迭代项目脚手架：
- 聚合多来源新闻（先从 RSS 开始）
- 做去重、索引
- 提供实时搜索 API
- 后续扩展为流式架构（Kafka/Redpanda + OpenSearch）

## 1. 项目里程碑

### Phase 1（当前）
- [x] FastAPI 服务骨架
- [x] RSS 抓取器（异步）
- [x] 内存索引 + 关键词搜索
- [x] 定时后台刷新

### Phase 2（下一步）
- [ ] 引入 PostgreSQL（持久化）
- [ ] 引入 OpenSearch/Elasticsearch（全文检索）
- [ ] 增加多源接入（Reddit/HN/Google News RSS）

### Phase 3
- [ ] 流式管道（Kafka）
- [ ] 事件驱动去重与 enrichment（NER/分类/摘要）
- [ ] WebSocket/SSE 实时推送

## 2. 快速启动

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --app-dir news_realtime
```

访问：
- `GET /health`
- `GET /search?q=ai`
- `POST /refresh`

## 3. 配置 RSS 源

编辑 `configs/sources.yaml`。

## 4. 目录结构

```
news_realtime/
  app/
    main.py
    models.py
    rss_client.py
    indexer.py
    service.py
  configs/
    sources.yaml
  scripts/
    benchmark_search.py
  tests/
    test_indexer.py
```
