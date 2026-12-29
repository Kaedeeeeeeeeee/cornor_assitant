# 文章模板（未上线）

`landing-page/` 里的文件会原样发布，所以模板放在这里，不会出现在网站上。

发布第一篇文章时：

1. 把 `ja-guide/index.html` 复制到 `landing-page/ja/guide/index.html`，把 `ja-guide/article.html` 复制到 `landing-page/ja/guide/<主题>/index.html`。
2. 替换所有 `{{…}}`。`{{SLUG}}` 用小写英文和连字符；App Store 链接的 ct 值是 `guide_<主题>`。
3. 在 `script/build_landing_pages.py` 的日语首页加上目录链接，重新生成首页。
4. 把两个网址加进 `sitemap.xml`，带 `lastmod`。
5. 只写应用真有的功能；系统设置的步骤附上 Apple 官方说明的链接。上线前给主人看稿。
