---
title: "账户、支付、续订、多币种"
wiki: "jr-academy-guide"
order: 7
description: "怎么开会员、支付方式、续订机制、退订流程、6 种货币自动切换、发票、跨设备同步"
---

## 账户管理一张图

```
/account                        账户页，打开就是基本信息
   ├── /account?tab=membership  会员订阅 + 付款记录
   ├── /account?tab=security    密码、注销账号
   └── /account?tab=referral    邀请好友
```

## 支付方式

匠人支持的 6 种支付通道：

| 方式 | 适用 | 货币 |
|------|------|------|
| **信用卡 / 借记卡** | 全球，主流 Visa / MC / Amex | 全部支持 |
| **Apple Pay** | iOS / macOS | 全部支持 |
| **Google Pay** | Android / Web | 全部支持 |
| **WeChat Pay 微信支付** | 中国大陆 + 境外微信 | CNY |
| **Alipay 支付宝** | 中国大陆 | CNY |
| **PayPal** | 全球 | USD / GBP |

**App 内购**走 Apple App Store / Google Play 自己通道（StoreKit IAP），价格可能比 Web 略高（因为平台抽成）。**移动端用户建议在 Web 完成订阅**，App 仅用于使用。

## 多币种自动切换

匠人按 IP 自动检测国家显示对应货币。会员现价是基础版 A$19.9、进阶版 A$39、高级版 A$95 每月，按澳元（AUD）结算。

| 国家 | 货币 |
|------|------|
| 🇦🇺 Australia | AUD |
| 🇺🇸 USA / Puerto Rico / Guam | USD |
| 🇨🇳 China + 🇹🇼 Taiwan + 🇭🇰 HK | CNY |
| 🇸🇬 Singapore | SGD |
| 🇲🇾 Malaysia | MYR |
| 🇬🇧 United Kingdom | GBP |

网站显示的其他货币按固定汇率折算，仅供参考。

其他国家默认 AUD。

### 强制切换货币

如果检测到货币不对（VPN 用户常见），可以：

1. URL 加 query 参数：`?currency=USD` （会写 cookie 30 天）
2. 或者用页面顶部的货币切换手动选

⚠️ **微信内嵌浏览器** 跳过自动检测（路由 IP 不准），默认 AUD，可以手动切。

## 续订机制

| 周期 | 默认 | 续订 |
|------|------|------|
| 月度订阅 | 自动续 | 每月在购买日自动扣 |
| 年度订阅 | 自动续 | 每年在购买日自动扣，**到期前 7 天邮件提醒** |
| Bootcamp 一次性 | — | 不自动续 |

[`/account?tab=membership`](https://jracademy.ai/account?tab=membership) 可以一键关闭自动续订。关闭后服务继续到当前周期结束。

## 取消 / 退订流程

### 取消订阅（关闭自动续）

- 路径：`/account?tab=membership` → “取消订阅” → 按提示确认
- 立即生效：是
- 已扣金额退还：单纯点“取消订阅”不等于申请退款，服务继续到当前付费周期结束。符合下面的条件想退款，要发邮件申请

### 退订（要钱回来）

会员（基础版、进阶版、高级版）月付和年付一样。购买后 7 天内，没用过任何会员权益，可以全额退款。续费也一样：扣款后 7 天内，新一期没用过任何会员权益，可以全额退款。

用过任何会员权益，或超过 7 天，当期已付的钱不退，权益用到当前付费周期结束。

**2026 年 12 月 24 日当天及之前扣款的**，有两种仍按当时的规则，没有大量使用就可以全额退款：首次付年费，付款后 14 天内；续费（月付、年付都算），扣款后 7 天内。

以上不影响你依澳洲消费者法等法律享有的权利，比如服务有严重问题时，你仍然可以要求退款。

下面这些都算“用过”：

- 学习会员课程或考证内容
- 使用 VPN
- 花掉赠送的 Credits 或 AI 额度
- 使用简历修改等服务
- 领取折扣购课
- 下载会员资料
- 免费参加付费活动

系统自动到账但没花掉的 Credits，不算用过。

完整规则见[退款政策](https://jracademy.ai/cancellation-refund-policy)。课程、Bootcamp、单独购买的 AI 会员和单独付费的服务，按该页各自的规定。

会员退款不用说明理由，发邮件到 hello@jracademy.ai，写上订单号和注册邮箱就行。课程和其他服务申请退款，要写上订单号和退订原因。

## 发票 / Invoice / Receipt

每次扣款后系统自动发邮件，含 PDF 发票：

- **澳洲用户**：含 GST（10%）注明，可入账报销
- **国际用户**：含国际付款 receipt，可用于公司报销

历史发票随时在 `/account?tab=membership` 下载。**澳洲企业用户**可以发邮件到 hello@jracademy.ai 提供 ABN，让发票出现在 GST 表里。

## 跨设备同步

一个账号可同时登录：

- 1 个 Web 浏览器
- 2 台移动设备（iOS + Android 或两台 iOS）
- 1 个微信小程序
- 多个 Chrome 插件

进度（学到第几章、错题本、收藏、Bootcamp 完成度）**全平台自动同步**。

⚠️ **同时登录限制**：超过 4 台并发登录会被踢最早的一台。这是为了防止账号共享 + 滥用。

## 邀请好友 / Referral

[`/account?tab=referral`](https://jracademy.ai/account?tab=referral) 复制你的邀请链接（里面带着你的邀请码），发给好友：

- 好友打开你的链接注册成功 → 你得 50 Credits，不用等好友付费，一般马上到账
- 2026 年 12 月 25 日起注册的好友，除了新用户都有的 50 Credits，再多得 100 Credits
- 有些邀请可能需要人工核对，核对通过后双方的 Credits 才会到账
- 注意：好友得从你的链接进来，新注册一个账号才算。用邮箱，或者用 Google、GitHub、LinkedIn 注册都行；已经有匠人账号的，再点链接登录不算。每个好友只算一次

**禁止滥用**：自己注册多账号刷邀请属于滥用，发现后我们会处理。

## 安全 / Privacy

- **密码**：bcrypt 哈希，不可逆
- **修改密码**：在 [`/account?tab=security`](https://jracademy.ai/account?tab=security) 修改
- **数据导出**：按 GDPR / 澳洲 Privacy Act，发邮件到 hello@jracademy.ai 可申请导出你的全部数据
- **删除账号**：在 [`/account?tab=security`](https://jracademy.ai/account?tab=security) 注销。页面上写明注销后订单和数据会丢失、无法找回，所以先想好再点

## 账单遇到问题

| 问题 | 解决 |
|------|------|
| 扣款失败，订阅暂停 | 发邮件到 hello@jracademy.ai |
| 重复扣款 | 邮箱提供两次扣款时间 + 金额，3 工作日内退多扣的 |
| 不认识的扣款 | 看 `/account?tab=membership` 历史；不是你的 → 可能账号被盗，立刻改密码 + 联系客服 |
| 货币不对 | 加 `?currency=AUD` query 或用页面顶部的货币切换 |
| 发票要 GST 信息 | 把 ABN 和订单号发到 hello@jracademy.ai |

## 客服

- **支付 / 账单 / 退订**：邮箱 hello@jracademy.ai + 订单号（必填）
- **账号被盗 / 异常登录**：紧急联系，标题写 "URGENT"
- **企业 / 团购方案**：[`/contact`](https://jracademy.ai/contact)

下一章是 FAQ 兜底，不在前面章节的零碎问题都汇总在那。
