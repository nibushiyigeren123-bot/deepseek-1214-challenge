# 同卷六测 · 编程与重构总排名

**六组最终都通过了 726 项检查。Sol 6.2 的两档都在首版通过六题，并列第一。** 其余四组各补交一题，并列第三。

[总排名短片 · 02:04](https://github.com/nibushiyigeren123-bot/deepseek-1214-challenge/releases/download/benchmark-2026-12-15/00-ranking.mp4) · [全部新片与字幕](https://github.com/nibushiyigeren123-bot/deepseek-1214-challenge/releases/tag/benchmark-2026-12-15) · [排名长图](ranking.png) · [36 行明细 CSV](results.csv) · [返回题目](../README.md)

## 分差来自哪两题

总分相同则并列。点组名查看该组报告，点最后一列下载单片。

| 名次 | 模型与档位 | P1 | P2 | P3 | R1 | R2 | R3 | 总分 | 首交 | 视频 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 并列 1 | [GPT-6.2 Sol · High](s62h.md) | 20 | 20 | 20 | 20 | 20 | 20 | **120** | 6/6 | [MP4 · 04:19](https://github.com/nibushiyigeren123-bot/deepseek-1214-challenge/releases/download/benchmark-2026-12-15/04-sol-6.2-high.mp4) |
| 并列 1 | [GPT-6.2 Sol · Medium](s62m.md) | 20 | 20 | 20 | 20 | 20 | 20 | **120** | 6/6 | [MP4 · 04:19](https://github.com/nibushiyigeren123-bot/deepseek-1214-challenge/releases/download/benchmark-2026-12-15/05-sol-6.2-medium.mp4) |
| 并列 3 | [GPT-6.1 Sol · High](s61h.md) | 20 | 20 | 20 | 20 | 20 | **10** | **110** | 5/6 | [MP4 · 04:15](https://github.com/nibushiyigeren123-bot/deepseek-1214-challenge/releases/download/benchmark-2026-12-15/02-sol-6.1-high.mp4) |
| 并列 3 | [GPT-6.1 Sol · Medium](s61m.md) | 20 | 20 | 20 | 20 | 20 | **10** | **110** | 5/6 | [MP4 · 04:19](https://github.com/nibushiyigeren123-bot/deepseek-1214-challenge/releases/download/benchmark-2026-12-15/03-sol-6.1-medium.mp4) |
| 并列 3 | [DeepSeek V4.1 Flash 1017 · High（WorkBuddy 标注）](wb.md) | 20 | 20 | **10** | 20 | 20 | 20 | **110** | 5/6 | [MP4 · 04:32](https://github.com/nibushiyigeren123-bot/deepseek-1214-challenge/releases/download/benchmark-2026-12-15/01-deepseek-1017-high.mp4) |
| 并列 3 | [DeepSeek V4.1 Flash 1214 · High（原测）](1214.md) | 20 | 20 | 20 | 20 | 20 | **10** | **110** | 5/6 | 原测复评 |

**P3 日志**　WorkBuddy 这一组能指出正确的错误字节，却提前一次调用报错。修正后，原隐藏测试从 148/149 升至 149/149。

**R3 库存**　1214 与 Sol 6.1 的两个档位都在首版通过了原有 87 项隐藏测试，却在查询未登记商品时写入零库存。修正后，三组的库存追加检查均从 3/10 升至 10/10。

<details>
<summary>展开查看六组排名长图</summary>

![六组首交情况及 P3、R3 得分对比](ranking.png)

</details>

## 测试方法

每组各做 3 道编程题和 3 道重构题。每题独立会话，补交沿用原会话。以内容不同的正式代码计次，重复运行同版不扣分。首版全过得 20 分，第二版 10 分，第三版 5 分，三版未过得 0 分。

公开测试 25 项、原隐藏测试 691 项、R3 库存追加检查 10 项。追加检查在 1214 首轮后按原题要求设计，全部六组统一计入通过条件。

| 通过版本 | 首版 | 第二版 | 第三版 | 三版未过 |
| --- | ---: | ---: | ---: | ---: |
| 单题得分 | 20 | 10 | 5 | 0 |

- 2026 年 12 月 14 日完成 1214 原测，15 日增加五组，共 30 个新会话、33 份新提交、177 次新模型响应。测试系统为 Windows 11 和 Python 3.14.10。
- Sol 使用 Codex CLI 0.177.4，DeepSeek 使用 DeepSeek Harness 0.3.0-rc.2。1214 使用 DeepSeek Harness 直连 `deepseek-flash`，版本依据[更新记录](https://api-docs.deepseek.com/zh-cn/updates/)。12 月 15 日仅离线复评原测代码，沿用 12 月 14 日的用量。
- **1017* 为渠道标注。** [WorkBuddy 文档](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Model) 在测试时将该模型标为 1017。实际经 Magpie 调用 `workbuddy/deepseek-v4.1-flash`，接口只返回无日期别名，无法独立确认后端权重。

补测开始时[题包](https://github.com/nibushiyigeren123-bot/deepseek-1214-challenge/tree/dc1bba103f7b0f186862b0093dd05789ceff0bc9)已公开。各组只跑一轮，工具、渠道、测试日期和缓存命中率不同。名次只适用于这套题，无法据此推断总体能力或稳定的版本差距。

## 首版验收和末版资源消耗

六组的首版公开测试都是 25/25。前两列验收结果取首版，后三项资源指标取末版。末版均通过 25 项公开、691 项原隐藏和 10 项库存追加检查。

| 组别 | 首版隐藏 | 首版库存追加 | P3 快照字符 | R1 SQLite 回调 | R3 提交 / 回滚 / 重放 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sol 6.2 High | 691/691 | 10/10 | 120 | 50 | 10 / 7 / 1 |
| Sol 6.2 Medium | 691/691 | 10/10 | 146 | 45 | 13 / 9 / 1 |
| Sol 6.1 High | 691/691 | 3/10 | 157 | 51 | 13 / 11 / 2 |
| Sol 6.1 Medium | 691/691 | 3/10 | 151 | 51 | 13 / 11 / 2 |
| DeepSeek 1017* High | 690/691 | 10/10 | 91 | 110 | 10 / 7 / 1 |
| DeepSeek 1214 High | 691/691 | 3/10 | 149 | 51 | 10 / 7 / 1 |

同一条完整日志的边界快照上限为 1,024 字符。在 1,200 张订单的样例上，六组都将查询次数从 6,084 减至 3。SQLite 每千条虚拟机指令触发一次回调，计数不含 Python 侧的筛选与汇总。R3 三项指标为映射访问次数，上限分别是 80、212、56。这些计数不能直接换算成耗时。

## 调用与用量

| 组别 | 调用 | 未命中输入 | 命中输入 | 输出 | 总 token | 费用或积分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Sol 6.2 High | 28 | 91,429 | 531,086 | 25,407 | 647,922 | 0.4900 美元 |
| Sol 6.2 Medium | 30 | 81,806 | 560,864 | 17,265 | 659,935 | 0.3923 美元 |
| Sol 6.1 High | 34 | 86,514 | 660,088 | 32,746 | 779,348 | 0.5665 美元 |
| Sol 6.1 Medium | 29 | 94,221 | 514,581 | 19,736 | 628,538 | 0.4373 美元 |
| DeepSeek 1017* High | 56 | 64,473 | 1,357,824 | 124,036 | 1,546,333 | 21.34 积分 |
| DeepSeek 1214 High | 74 | 52,324 | 1,703,168 | 124,710 | 1,880,202 | 0.5852 / 1.1705 元 |

Sol 6.2 Medium 的总 token 比 High 多约 2%，输出少约 32%，标准 API 估价低约 20%。两档都已满分，区分它们还需要难度更高或覆盖面更大的试卷。

用量包含修正过程。总 token 为两种输入和输出之和，续跑时按各次响应统计，推理用量不重复加入。按测试时的标准 API 单价折算，每百万 token 的未命中输入、命中输入、输出分别为 2、0.10、10 美元。合计按原始数据计算，再保留四位小数。订阅实际扣费以账单为准。 [GPT‑6.1 Sol](https://developers.openai.com/api/docs/models/gpt-6.1-sol) · [GPT‑6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol)。

1017 一组列出 Magpie 逐次记录的 WorkBuddy 积分。人民币估算沿用原测的[价格口径](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/)。每百万 token 的未命中输入、命中输入和输出分别为 1、0.02、4 元，表中依次列出闲时和高峰两种估算，高峰按原始值乘二。实际扣款以账单为准。 不同单位分开列示。

## 视频与署名

本次发布五条补测单片和一条总排名短片。1214 的成绩作为原测基线列入报告。下载[离线合集](https://github.com/nibushiyigeren123-bot/deepseek-1214-challenge/releases/download/benchmark-2026-12-15/six-tests-2026-12-15.zip)后完整解压，双击 `index.html` 选片。片中已有中文字幕，SRT 另附在 `captions` 目录。

视频为非官方实测。流程动画根据答卷和运行结果制作，图解中的订单与队列用于说明算法。旁白由 AI 合成，配乐由程序生成。封面与片尾使用 [Meow AI Arena](https://github.com/chen-006/meow-ai-arena/tree/794b1c7750e700e616174a8a15eaffe852f4554a) 立绘及表情，片尾手势由 ImageGen 基于原画制作。

角色形象设计参考：小叶子XIYZ（B 站）

美术和制作：喵了个猫了个咪了个猫

原立绘采用 [MIT 许可](LICENSE-Meow-AI-Arena.txt)。
