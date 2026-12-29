# 文章模板（未上线）

`landing-page/` 里的文件会原样发布，所以模板放在这里，不会出现在网站上。

第一篇文章（`hot-corners`）和目录页已经在 `landing-page/ja/guide/`。加新文章时：

1. 照 `landing-page/ja/guide/hot-corners/index.html` 的结构新建 `landing-page/ja/guide/<主题>/index.html`，也可以从 `ja-guide/article.html` 开始，替换所有 `{{…}}`。主题用小写英文和连字符；App Store 链接的 ct 值是 `guide_<主题>`，每篇不同。
2. 在 `landing-page/ja/guide/index.html` 加上链接。
3. 把网址加进 `sitemap.xml`，带 `lastmod`。
4. 只写应用真有的功能；系统设置的步骤附上 Apple 官方说明的链接。上线前给主人看稿。
