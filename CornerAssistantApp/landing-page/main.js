const SITE_BASE_URL = "https://cornerpeek.zhangshifeng.dev/";
const GA_MEASUREMENT_ID =
    window.PEEK_GA_MEASUREMENT_ID ||
    document.documentElement.getAttribute("data-ga-measurement-id") ||
    "";

const HOME_PATHS = { zh: "zh-hans/", en: "en/", ja: "ja/" };
const translations = {
    zh: {
        label: "中",
        htmlLang: "zh-CN",
        meta: {
            privacy: {
                title: "Corner Peek 隐私政策",
                description: "了解 Corner Peek macOS 应用如何处理本地数据、网页访问、搜索请求和官网分析。",
                ogTitle: "Corner Peek 隐私政策",
                ogDescription: "Corner Peek 不需要账号，应用偏好和固定站点保存在你的 Mac 本地。",
                twitterTitle: "Corner Peek 隐私政策",
                twitterDescription: "Corner Peek 不需要账号，应用偏好和固定站点保存在你的 Mac 本地。"
            },
            support: {
                title: "Corner Peek 技术支持",
                description: "Corner Peek macOS 应用的常见问题、使用方式、系统要求和支持邮箱。",
                ogTitle: "Corner Peek 技术支持",
                ogDescription: "查看 Corner Peek 的热角唤出、搜索、标签页、固定站点和支持联系方式。",
                twitterTitle: "Corner Peek 技术支持",
                twitterDescription: "查看 Corner Peek 的热角唤出、搜索、标签页、固定站点和支持联系方式。"
            }
        },
        text: {
            navHome: "首页",
            navPrivacy: "隐私",
            navSupport: "技术支持",
            fSupport: "技术支持",
            privacyHeroTitle: "隐私政策",
            privacyHeroSub: "Corner Peek 的原则很简单：应用里的个人使用数据留在你的 Mac 上。官网分析与 App 本身分开处理。",
            lastUpdated: "最后更新：2026 年 12 月 29 日",
            policy1Title: "1. 应用内信息收集",
            policy1Body: "Corner Peek 不要求账号登录，也不会把你的姓名、邮箱、位置、浏览记录或使用行为发送到开发者服务器。",
            policy2Title: "2. 本地数据存储",
            policy2Body: "语言、热角、窗口尺寸、固定网站和其他偏好设置只保存在你的 Mac 本地。设置保存在你的 Mac 上，删除 App 后可能仍会保留。",
            policy3Title: "3. 网页访问与搜索",
            policy3Body: "Corner Peek 内置 WebKit 浏览器。你打开网页时，请求直接发送给对应网站；你输入关键词或查看搜索建议时，请求会发送给默认搜索服务。打开网站和显示固定栏时，App 会把网站域名发给 Google，用来取得网站图标。Corner Peek 不会拦截、记录或分析这些浏览内容。",
            policy4Title: "4. 麦克风权限",
            policy4Body: "Corner Peek 本身不会录音。你在内置浏览器中打开的网站可能会请求麦克风权限，用于网页通话、语音输入等功能。授权由 macOS 和对应网站处理，你可以在系统设置中撤销权限。",
            policy5Title: "5. 官网分析",
            policy5Body: "Corner Peek 官网可能使用 Google Analytics 等分析工具了解页面访问、来源和按钮点击。该分析只用于官网，不嵌入 macOS 应用。你可以通过浏览器设置、内容拦截器或隐私插件限制这类分析。",
            policy6Title: "6. 第三方网站",
            policy6Body: "你在 Corner Peek 内访问的网站由对应第三方运营，它们可能有自己的 Cookie、登录状态、分析工具和隐私政策。",
            policy7Title: "7. 联系方式",
            policy7Body: "如果你对隐私政策有问题，请发送邮件至 f.shera.09@gmail.com。",
            supportHeroTitle: "技术支持",
            supportHeroSub: "这里整理了 Corner Peek 首发版本最常见的使用问题。需要人工支持时，可以直接发邮件。",
            q1Title: "如何唤出 Corner Peek 面板？",
            q1Body: "把鼠标移到你设置的热角，Corner Peek 会从屏幕边缘滑出。初始是左下角，右键点击菜单栏图标，在“热角设置”里可以更改。",
            q2Title: "如何隐藏或固定面板？",
            q2Body: "在面板外点一下，或点击菜单栏图标，面板就会收起。只移开鼠标不会收起。想让它一直开着，可以点面板左上角的图钉。",
            q3Title: "如何搜索或打开网址？",
            q3Body: "在面板搜索框输入关键词并按回车即可搜索；输入完整网址时，Corner Peek 会直接打开对应网页。",
            q4Title: "如何管理常用网站？",
            q4Body: "打开网页后使用固定操作加入常用网站列表。你可以从侧栏快速打开，也可以移除不再需要的网站。",
            q5Title: "Corner Peek 支持多标签吗？",
            q5Body: "支持。你可以新建、关闭和切换标签页，用轻量面板完成临时浏览任务。",
            q6Title: "应用需要什么系统版本？",
            q6Body: "Corner Peek 需要 macOS 15.0 或更高版本。",
            q7Title: "如何联系支持？",
            q7Body: "请发送邮件到 f.shera.09@gmail.com，并尽量附上 macOS 版本、Corner Peek 版本、问题步骤和截图。",
            contactText: "需要人工支持或想反馈功能建议？",
            contactButton: "发送邮件"
        }
    },
    en: {
        label: "EN",
        htmlLang: "en",
        meta: {
            privacy: {
                title: "Corner Peek Privacy Policy",
                description: "Learn how Corner Peek for macOS handles local data, web browsing, search requests, and website analytics.",
                ogTitle: "Corner Peek Privacy Policy",
                ogDescription: "Corner Peek does not require an account. Preferences and pinned sites stay on your Mac.",
                twitterTitle: "Corner Peek Privacy Policy",
                twitterDescription: "Corner Peek does not require an account. Preferences and pinned sites stay on your Mac."
            },
            support: {
                title: "Corner Peek Support",
                description: "Common questions, system requirements, and support contact for Corner Peek for macOS.",
                ogTitle: "Corner Peek Support",
                ogDescription: "Get help with hot corners, search, tabs, pinned sites, and support contact details.",
                twitterTitle: "Corner Peek Support",
                twitterDescription: "Get help with hot corners, search, tabs, pinned sites, and support contact details."
            }
        },
        text: {
            navHome: "Home",
            navPrivacy: "Privacy",
            navSupport: "Support",
            fSupport: "Support",
            privacyHeroTitle: "Privacy Policy",
            privacyHeroSub: "Corner Peek's rule is simple: personal app data stays on your Mac. Website analytics are handled separately from the app.",
            lastUpdated: "Last updated: December 29, 2026",
            policy1Title: "1. In-app information collection",
            policy1Body: "Corner Peek does not require an account and does not send your name, email, location, browsing history, or usage behavior to developer-operated servers.",
            policy2Title: "2. Local data storage",
            policy2Body: "Language, hot corner, window size, pinned sites, and other preferences are stored locally on your Mac. Settings are saved on your Mac and may remain after you delete the app.",
            policy3Title: "3. Web browsing and search",
            policy3Body: "Corner Peek includes a WebKit browser. Web requests go directly to the sites you visit. Keyword searches and suggestions go to the default search service. When you open a site or the pinned bar is shown, the app sends the site's domain name to Google to get the site's icon. Corner Peek does not intercept, log, or analyze browsing content.",
            policy4Title: "4. Microphone permission",
            policy4Body: "Corner Peek itself does not record audio. Websites opened inside the built-in browser may request microphone access for features such as calls or voice input. Permission is handled by macOS and the website, and you can revoke it in System Settings.",
            policy5Title: "5. Website analytics",
            policy5Body: "The Corner Peek website may use analytics tools such as Google Analytics to understand page views, referrers, and button clicks. This applies to the public website only and is not embedded in the macOS app. You can limit analytics through browser settings, content blockers, or privacy extensions.",
            policy6Title: "6. Third-party websites",
            policy6Body: "Websites you visit inside Corner Peek are operated by third parties and may use their own cookies, login states, analytics tools, and privacy policies.",
            policy7Title: "7. Contact",
            policy7Body: "Questions about this policy can be sent to f.shera.09@gmail.com.",
            supportHeroTitle: "Support",
            supportHeroSub: "Common questions for the first release of Corner Peek. For direct help, email support.",
            q1Title: "How do I reveal the Corner Peek panel?",
            q1Body: "Move your cursor to the hot corner you configured and Corner Peek slides out from the screen edge. It is set to the bottom left at first; right-click the menu bar icon and choose Hot Corner to change it.",
            q2Title: "How do I hide or pin the panel?",
            q2Body: "Click outside the panel, or click the menu bar icon, to hide it. Moving the cursor away does not hide it. To keep it open, click the pin at the top left of the panel.",
            q3Title: "How do I search or open a URL?",
            q3Body: "Type a keyword and press Return to search. Type a full URL to open that page directly.",
            q4Title: "How do I manage pinned sites?",
            q4Body: "Open a page and use the pin action to add it to your pinned sites. You can launch it from the sidebar or remove it later.",
            q5Title: "Does Corner Peek support tabs?",
            q5Body: "Yes. You can create, close, and switch tabs for lightweight browsing tasks.",
            q6Title: "What system version does Corner Peek require?",
            q6Body: "Corner Peek requires macOS 15.0 or later.",
            q7Title: "How do I contact support?",
            q7Body: "Email f.shera.09@gmail.com with your macOS version, Corner Peek version, reproduction steps, and screenshots if possible.",
            contactText: "Need help or want to suggest a feature?",
            contactButton: "Email support"
        }
    },
    ja: {
        label: "日",
        htmlLang: "ja",
        meta: {
            privacy: {
                title: "Corner Peek プライバシーポリシー",
                description: "Corner Peek for macOS のローカルデータ、Web アクセス、検索リクエスト、Web サイト分析の扱いについて説明します。",
                ogTitle: "Corner Peek プライバシーポリシー",
                ogDescription: "Corner Peek はアカウント不要で、設定と固定サイトは Mac に保存されます。",
                twitterTitle: "Corner Peek プライバシーポリシー",
                twitterDescription: "Corner Peek はアカウント不要で、設定と固定サイトは Mac に保存されます。"
            },
            support: {
                title: "Corner Peek サポート",
                description: "Corner Peek for macOS のよくある質問、動作環境、サポート連絡先です。",
                ogTitle: "Corner Peek サポート",
                ogDescription: "ホットコーナー、検索、タブ、固定サイト、サポート連絡先を確認できます。",
                twitterTitle: "Corner Peek サポート",
                twitterDescription: "ホットコーナー、検索、タブ、固定サイト、サポート連絡先を確認できます。"
            }
        },
        text: {
            navHome: "ホーム",
            navPrivacy: "プライバシー",
            navSupport: "サポート",
            fSupport: "サポート",
            privacyHeroTitle: "プライバシーポリシー",
            privacyHeroSub: "Corner Peek の方針はシンプルです。アプリ内の個人利用データは Mac に保存され、Web サイト分析はアプリとは別に扱われます。",
            lastUpdated: "最終更新日：2026年12月29日",
            policy1Title: "1. アプリ内の情報収集",
            policy1Body: "Corner Peek はアカウントを必要とせず、名前、メール、位置情報、閲覧履歴、利用行動を開発者のサーバーへ送信しません。",
            policy2Title: "2. ローカルデータ保存",
            policy2Body: "言語、ホットコーナー、ウィンドウサイズ、固定サイト、その他の設定は Mac にローカル保存されます。設定は Mac に保存され、アプリを削除した後も残る場合があります。",
            policy3Title: "3. Web アクセスと検索",
            policy3Body: "Corner Peek には WebKit ブラウザが含まれます。Web リクエストは訪問先サイトへ直接送信されます。キーワード検索や候補表示は既定の検索サービスへ送信されます。サイトを開くときと固定欄を表示するときは、サイトのアイコンを取得するため、アプリがサイトのドメイン名を Google に送信します。Corner Peek は閲覧内容を傍受、記録、分析しません。",
            policy4Title: "4. マイク権限",
            policy4Body: "Corner Peek 自体は音声を録音しません。内蔵ブラウザで開いた Web サイトが、通話や音声入力などのためにマイク権限を求める場合があります。権限は macOS と対象サイトが処理し、システム設定で取り消すことができます。",
            policy5Title: "5. Web サイト分析",
            policy5Body: "Corner Peek の Web サイトでは、ページ閲覧、参照元、ボタンクリックを把握するために Google Analytics などの分析ツールを使用する場合があります。これは公開 Web サイトのみを対象とし、macOS アプリには組み込まれません。ブラウザ設定、コンテンツブロッカー、プライバシー拡張で制限できます。",
            policy6Title: "6. 第三者の Web サイト",
            policy6Body: "Corner Peek 内で訪問する Web サイトは第三者が運営しており、独自の Cookie、ログイン状態、分析ツール、プライバシーポリシーを持つ場合があります。",
            policy7Title: "7. 連絡先",
            policy7Body: "このポリシーに関する質問は f.shera.09@gmail.com までお送りください。",
            supportHeroTitle: "サポート",
            supportHeroSub: "Corner Peek 初回リリースでよくある質問です。直接のサポートが必要な場合はメールでご連絡ください。",
            q1Title: "Corner Peek パネルを表示するには？",
            q1Body: "設定したホットコーナーにカーソルを移動すると、Corner Peek が画面端から表示されます。最初は左下です。メニューバーのアイコンを右クリックして「ホットコーナー」から変えられます。",
            q2Title: "パネルを隠す、または固定するには？",
            q2Body: "パネルの外側をクリックするか、メニューバーのアイコンをクリックすると隠れます。カーソルを離すだけでは隠れません。開いたままにしたいときは、パネル左上のピンを押してください。",
            q3Title: "検索や URL を開くには？",
            q3Body: "キーワードを入力して Return を押すと検索できます。完全な URL を入力すると、そのページを直接開きます。",
            q4Title: "固定サイトを管理するには？",
            q4Body: "ページを開いた状態で固定操作を使うと、固定サイトに追加できます。サイドバーから開いたり、不要になったサイトを削除したりできます。",
            q5Title: "Corner Peek はタブに対応していますか？",
            q5Body: "はい。軽いブラウズ作業向けに、タブの作成、終了、切り替えができます。",
            q6Title: "必要な macOS バージョンは？",
            q6Body: "Corner Peek には macOS 15.0 以降が必要です。",
            q7Title: "サポートに連絡するには？",
            q7Body: "macOS バージョン、Corner Peek バージョン、再現手順、可能であればスクリーンショットを添えて f.shera.09@gmail.com までメールしてください。",
            contactText: "サポートや機能提案が必要ですか？",
            contactButton: "メールを送る"
        }
    }
};

document.addEventListener("DOMContentLoaded", () => {
    const initialLanguage = getInitialLanguage();
    setupLanguageSwitcher(initialLanguage);
    setLanguage(initialLanguage, false);
    setupAnalytics();
    setupTrackedLinks();
});

function getInitialLanguage() {
    // The homepages link here with ?lang=ja|en|zh so the visitor keeps their language.
    const requested = new URLSearchParams(window.location.search).get("lang");
    if (requested && translations[requested]) {
        return requested;
    }

    const saved = localStorage.getItem("peek_lang");
    if (saved && translations[saved]) {
        return saved;
    }

    const browserLanguage = navigator.language.toLowerCase();
    if (browserLanguage.startsWith("ja")) return "ja";
    if (browserLanguage.startsWith("en")) return "en";
    return "zh";
}

function setupLanguageSwitcher(currentLanguage) {
    document.querySelectorAll("[data-lang]").forEach((button) => {
        button.setAttribute("aria-pressed", String(button.dataset.lang === currentLanguage));
        button.addEventListener("click", (event) => {
            event.preventDefault();
            // Drop ?lang= so a reload keeps the language chosen here.
            const url = new URL(window.location.href);
            url.searchParams.delete("lang");
            window.history.replaceState(null, "", url);
            setLanguage(button.dataset.lang, true);
        });
    });
}

function setLanguage(language, shouldTrack) {
    const selected = translations[language] ? language : "zh";
    const page = document.body.dataset.page;
    const locale = translations[selected];

    localStorage.setItem("peek_lang", selected);
    document.documentElement.lang = locale.htmlLang;

    document.querySelectorAll("[data-lang]").forEach((button) => {
        button.setAttribute("aria-pressed", String(button.dataset.lang === selected));
    });

    document.querySelectorAll("[data-i18n]").forEach((element) => {
        const key = element.getAttribute("data-i18n");
        const value = locale.text[key];
        if (value) element.textContent = value;
    });

    document.querySelectorAll('.brand, .footer-brand, [data-i18n="navHome"]').forEach((link) => {
        link.setAttribute("href", HOME_PATHS[selected]);
    });

    const pageMeta = locale.meta[page];
    document.querySelectorAll("[data-i18n-meta]").forEach((element) => {
        const key = element.getAttribute("data-i18n-meta");
        const value = pageMeta[key];
        if (!value) return;
        if (element.tagName === "TITLE") {
            document.title = value;
        } else {
            element.setAttribute("content", value);
        }
    });

    if (shouldTrack) {
        trackEvent("language_change", {
            language: selected,
            page
        });
    }
}

function setupAnalytics() {
    if (!/^G-[A-Z0-9]+$/.test(GA_MEASUREMENT_ID)) {
        window.peekAnalyticsEnabled = false;
        return;
    }

    window.peekAnalyticsEnabled = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function gtag() {
        window.dataLayer.push(arguments);
    };

    const script = document.createElement("script");
    script.async = true;
    script.src = `https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(GA_MEASUREMENT_ID)}`;
    document.head.appendChild(script);

    window.gtag("js", new Date());
    window.gtag("config", GA_MEASUREMENT_ID, {
        page_title: document.title,
        page_location: window.location.href
    });
}

function setupTrackedLinks() {
    document.querySelectorAll("[data-analytics-event]").forEach((element) => {
        element.addEventListener("click", (event) => {
            if (element.classList.contains("is-disabled")) {
                event.preventDefault();
            }

            trackEvent(element.dataset.analyticsEvent, {
                page: document.body.dataset.page,
                href: element.getAttribute("href") || ""
            });
        });
    });
}

function trackEvent(name, params = {}) {
    if (!window.peekAnalyticsEnabled || typeof window.gtag !== "function") {
        return;
    }

    window.gtag("event", name, params);
}

window.PeekLanding = {
    siteBaseUrl: SITE_BASE_URL,
    analyticsEnabled: () => Boolean(window.peekAnalyticsEnabled),
    setLanguage
};
