# 站点性能与结构基线

> 口径说明：以下数字来自 Playwright Chromium 固定视口实测（非 Lighthouse、非 RUM），
> 只作趋势参照。复测方法见文末。

## 2026-12-11 实测（改动前基线）

| 指标 | 桌面 1440×900 | 移动 390×844 |
|---|---:|---:|
| LCP | 1216 ms | 880 ms |
| CLS | 0.0004 | 0.0015 |
| 请求失败 | 0 | 0 |
| networkidle 耗时 | 16.4 s | 4.5 s |

解读：LCP/CLS 优秀；桌面 networkidle 偏慢，主要由 Google Fonts 与同步加载的分析脚本拖尾。

## 2026-12-11 已实施的改动（待部署后复测）

- 分析脚本从阻塞 `<script>`（extra_javascript）改为 `async + fetchpriority="low"`
  （main.html 注入），配合脚本内的 idle 初始化。
- 全站 1747 页补齐 Open Graph / Twitter 卡片（og-card.png 由
  `scripts/make-og-image.py` 生成并提交，不在 CI 临时渲染）。
- `scripts/check-site-html.sh` 纳入 Pages 构建（非阻塞）：校验关键页 OG 完整性
  与分析脚本非阻塞加载。

## 复测方法

```bash
# 静态检查（无需浏览器）
mkdocs build -d site && bash scripts/check-site-html.sh site

# 浏览器指标（需要 Playwright）
node - <<'EOF'
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ headless: true });
  for (const vp of [{ n: 'desktop', width: 1440, height: 900 }, { n: 'mobile', width: 390, height: 844 }]) {
    const p = await b.newPage({ viewport: { width: vp.width, height: vp.height } });
    await p.addInitScript(() => { window.__lcp = 0; window.__cls = 0;
      new PerformanceObserver(l => { for (const e of l.getEntries()) window.__lcp = e.startTime; })
        .observe({ type: 'largest-contentful-paint', buffered: true });
      new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; })
        .observe({ type: 'layout-shift', buffered: true }); });
    await p.goto('https://zhubao315.github.io/uSkill/', { waitUntil: 'networkidle', timeout: 45000 });
    await p.waitForTimeout(1200);
    console.log(vp.n, await p.evaluate(() => ({ lcp: Math.round(window.__lcp), cls: +window.__cls.toFixed(4) })));
    await p.close();
  }
  await b.close();
})();
EOF
```