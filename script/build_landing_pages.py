#!/usr/bin/env python3
"""Build the static Corner Peek homepages (ja / en / zh-Hans).

Edit the copy here, then run this script. The generated HTML is committed, so the
Pages workflow uploads it as is. `--check` fails when the committed HTML is stale.

Every product claim below is checked against the app source. In particular the panel
closes on a click outside it (SlidePanelController.handleGlobalMouseDown), not when
the cursor merely leaves it.
"""
from __future__ import annotations

import argparse
import json
import sys
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LANDING_DIR = ROOT / "CornerAssistantApp" / "landing-page"
BASE_URL = "https://cornerpeek.zhangshifeng.dev/"
APP_STORE_ID = "6785167787"
APP_STORE_QUERY = "pt=128653551&ct=website&mt=8"
SUPPORT_EMAIL = "f.shera.09@gmail.com"
LANGUAGES = {"ja": "日本語", "en": "English", "zh-hans": "简体中文"}
HTML_LANG = {"ja": "ja", "en": "en", "zh-hans": "zh-Hans"}

COPY = {
    "ja": {
        "locale": "ja_JP",
        "storefront": "jp",
        "price": ("1000", "JPY"),
        "badge": ("Mac App Storeからダウンロード", 168, 48),
        "title": "Corner Peek｜Macの画面の角から開く小さなブラウザ",
        "description": "Corner Peekは、Macの画面の角にカーソルを寄せると小さなブラウザが開くメニューバーアプリです。検索、タブ、よく使うサイトの固定に対応。¥1,000の買い切り、macOS 15以降、登録不要。",
        "skip": "本文へ",
        "nav_label": "ページ内メニュー",
        "lang_label": "言語",
        "nav": [("how", "使い方"), ("compare", "ホットコーナーとの違い"), ("data", "データ"), ("faq", "よくある質問")],
        "h1": ["画面の角に、", "小さなブラウザ。"],
        "lead": "Corner Peekは、画面の角にカーソルを寄せると小さなブラウザが開くMacアプリです。調べものが済んだら、パネルの外側をクリックするだけで隠れます。",
        "facts": "¥1,000（買い切り）・macOS 15以降・登録不要",
        "alt_web": "Corner Peekのパネル。左端に固定したサイトのアイコンが並び、iPhoneアプリ「にゃん蔵庫」の公式サイトを表示している",
        "alt_search": "Corner Peekの検索画面。「東京 天気」と入力し、検索候補が並んでいる",
        "how_title": ["寄せて開く。", "外をクリックして隠す。"],
        "steps": [
            ("カーソルを角に寄せる", "選んだ角にカーソルを寄せると、パネルが滑り出てきます。ショートカットを覚える必要はありません。"),
            ("検索する、サイトを開く", "「＋」で新しいタブを開き、キーワードを入力するとGoogleで検索できます。URLなら、そのページを開きます。固定したサイトは、アイコンを押すだけです。"),
            ("パネルの外側をクリックする", "パネルが隠れて、元の作業に戻れます。開いたままにしたいときは、左上のピンを押してください。"),
        ],
        "how_note": "メニューバーのアイコンをクリックしても、開いたり隠したりできます。",
        "corner_title": "開く角は、4つから選べます",
        "corners": ["左上", "右上", "左下", "右下"],
        "corner_note": "ボタンで角を切り替えられます。画面の端の白い印が、カーソルに反応する範囲です。1920×1080の画面に、最初の大きさのパネルを置いた比率で描いています。角の設定は、メニューバーのアイコンを右クリックして「ホットコーナー」から変えられます。",
        "search_title": ["ブラウザに切り替えず、", "その場で検索。"],
        "search_body": "新しいタブを開くと、検索欄にすぐ文字を入力できます。2文字目から検索候補も出ます。作業中のウインドウはそのままなので、調べたことをすぐ手元に書き写せます。",
        "side_title": ["毎日見るサイトを、", "横に並べておく。"],
        "side": [
            ("ピン", "パネルを開いたままにします"),
            ("固定したサイト", "次に起動したときも残ります。最初はChatGPT、Google Tasks、Slack、Notionが入っていて、右クリックで外せます"),
            ("開いているタブ", "右クリックで「固定欄に追加」できます。固定していないタブは、アプリを終了すると閉じます"),
            ("新しいタブ", "検索欄を開きます"),
        ],
        "size": "パネルの大きさは、端をドラッグして変えられます。幅は576〜900、高さは600〜1200ポイントの範囲で、画面に収まるところまで広げられます。変えた大きさは次回も同じです。",
        "compare_title": ["macOSの", "ホットコーナーとの違い"],
        "compare_intro": "macOSにも、画面の角で機能を呼び出す「ホットコーナー」があります。Corner Peekは、それとは別に動くアプリです。",
        "compare_head": ("macOSのホットコーナー", "Corner Peek"),
        "compare_rows": [
            ("できること", "通知センターを開く、画面をロックするなど、macOSの機能を呼び出す", "検索やWebページの表示ができる、小さなブラウザを開く"),
            ("使える角", "4つの角それぞれに、別の機能を割り当てる", "4つの角から1つを選ぶ"),
            ("最初の設定", "右下にクイックメモ", "左下"),
            ("設定する場所", "システム設定の「デスクトップとDock」→「ホットコーナー」", "メニューバーのアイコンを右クリック→「ホットコーナー」"),
        ],
        "together_title": "一緒に使えますか？",
        "together": "はい。Corner Peekは、macOSのホットコーナーの設定を変えません。最初の設定では角も重ならないので、そのまま使えます。同じ角を選ぶと両方が動くことがあるため、別の角に分けるのがおすすめです。",
        "apple_link": ("Appleの説明：Macでホットコーナーを使用する", "https://support.apple.com/ja-jp/guide/mac-help/mchlp3000/mac"),
        "off_title": "使わないときは",
        "off": "メニューバーのアイコンを右クリックして「Corner Peek を終了」を選ぶと、角に寄せても開かなくなります。また使うときは、アプリを起動してください。同じメニューの「ログイン時に起動」をオンにすると、Macにログインしたときに自動で起動します。",
        "web_title": ["開けるページ、", "できないこと"],
        "can_title": "開けるもの",
        "can": [
            "「https」で始まるWebページ。表示にはSafariと同じWebKitを使います",
            "ログインが必要なサイト。Safariのログイン状態は引き継がれないので、最初に一度ログインしてください",
            "マイクを使うサイト。macOSの確認画面で許可した場合だけ使えます",
        ],
        "cannot_title": "対応していないもの",
        "cannot": [
            "「http」で始まる、暗号化されていないページ",
            "ファイルのダウンロードとアップロード、カメラの利用",
            "拡張機能、ブックマーク、履歴の一覧",
        ],
        "web_note": "サイトによっては、一部の機能が動かなかったり、ログインできなかったりすることがあります。前のページに戻るときは、トラックパッドを2本指でスワイプします。戻るボタンはありません。",
        "data_title": ["必要な権限と、", "データの行き先"],
        "perm": "アクセシビリティや画面収録の許可は必要ありません。マイクの確認が出るのは、開いたサイトがマイクを使おうとしたときだけです。",
        "data_rows": [
            ("角や言語の設定、パネルの大きさ、固定したサイト", "お使いのMacの中に保存"),
            ("サイトのCookieとログイン状態", "お使いのMacの中に、Safariとは別に保存"),
            ("検索欄に入力した文字", "検索と候補の表示のため、Googleへ送信（候補は2文字目から）"),
            ("開いたサイトのドメイン名", "サイトのアイコンを表示するため、Googleへ送信"),
            ("開発者への送信", "なし。解析や広告の仕組みも入っていません"),
        ],
        "data_note": "起動すると、固定欄のいちばん上のサイトを自動で読み込みます（最初はChatGPT）。開いたサイトには、ふつうのブラウザと同じように通信が発生します。",
        "privacy_link": "プライバシーポリシー",
        "faq_title": "よくある質問",
        "faq": [
            ("どのMacで使えますか？", "macOS 15以降のMacで使えます。iPhone版とiPad版はありません。"),
            ("会員登録は必要ですか？", "必要ありません。Mac App Storeからダウンロードして、すぐに使えます。"),
            ("月額料金はかかりますか？", "かかりません。¥1,000の買い切りで、サブスクリプションもアプリ内課金もありません。"),
            ("カーソルを離しても隠れません。", "カーソルを離すだけでは隠れません。パネルの外側をクリックするか、メニューバーのアイコンをクリックしてください。それでも隠れないときは、左上のピンがオンになっていないか確認してください。"),
            ("角に寄せても開きません。", "メニューバーにCorner Peekのアイコンがあるか確認してください。なければアプリを起動します。アイコンがあるときは、右クリックして「ホットコーナー」で選んでいる角を確かめてください。"),
            ("複数のディスプレイで使えますか？", "使えます。どのディスプレイでも、選んだ角にカーソルを寄せると、その画面にパネルが開きます。"),
            ("Safariやほかのブラウザアプリと何が違いますか？", "Safariの代わりではなく、作業の途中で少しだけ調べたいときのためのアプリです。必要なときだけ画面の角から開き、使わない間は画面に残りません。ブックマークや拡張機能を使った作業には、ふだんのブラウザが向いています。"),
            ("データはどこに保存されますか？", "設定、固定したサイト、ログイン状態は、お使いのMacの中に保存されます。開発者のサーバーには送られません。検索欄の文字とサイトのドメイン名は、検索やアイコンの表示のためにGoogleへ送られます。"),
        ],
        "support_text": "解決しないときは、メールでお知らせください。",
        "support_link": "サポート",
        "end_title": ["ちょっと調べて、", "すぐ戻る。"],
        "price_note": "価格は日本のMac App Storeでの税込価格です（2026年12月29日時点）。",
        "legal": "画面はCorner Peek 1.0.1で撮影しました。表示中のページは、同じ開発者のiPhoneアプリ「にゃん蔵庫」の公式サイトです。ChatGPT、Google、Slack、Notionの各提供元とは関係ありません。Mac、macOS、Safari、Mac App StoreはApple Inc.の商標です。",
        "features": ["画面の4つの角から1つを選んで開くパネル", "キーワード検索とURL入力", "タブ", "よく使うサイトの固定", "パネルの大きさの変更"],
    },
    "en": {
        "locale": "en_US",
        "storefront": "us",
        "price": ("5.99", "USD"),
        "badge": ("Download on the Mac App Store", 188, 48),
        "title": "Corner Peek | A small browser in the corner of your Mac",
        "description": "Corner Peek is a Mac menu bar app that opens a small browser when you move the cursor to a corner of the screen. Search, tabs and pinned sites. $5.99 once, macOS 15 or later, no account.",
        "skip": "Skip to content",
        "nav_label": "On this page",
        "lang_label": "Language",
        "nav": [("how", "How it works"), ("compare", "vs. Hot Corners"), ("data", "Data"), ("faq", "FAQ")],
        "h1": ["A small browser", "in the corner", "of your screen."],
        "lead": "Corner Peek is a Mac app that opens a small browser when you move the cursor to a corner of the screen. Look something up, then click outside the panel to put it away.",
        "facts": "$5.99, one-time purchase · macOS 15 or later · No account",
        "alt_web": "The Corner Peek panel, with pinned site icons down the left edge and the website of the iPhone app Nyanzoko open",
        "alt_search": "Corner Peek’s search screen with “tokyo weather” typed in and a list of suggestions",
        "how_title": ["Move in to open.", "Click away to hide."],
        "steps": [
            ("Move the cursor to the corner", "The panel slides out from the corner you chose. There is no shortcut to remember."),
            ("Search or open a site", "Click + for a new tab, then type a keyword to search Google or a URL to go straight to the page. Pinned sites are one click away."),
            ("Click outside the panel", "It slides away and you are back where you were. To keep it open, click the pin at the top left."),
        ],
        "how_note": "Clicking the menu bar icon also opens and hides the panel.",
        "corner_title": "Pick any of the four corners",
        "corners": ["Top left", "Top right", "Bottom left", "Bottom right"],
        "corner_note": "Use the buttons to switch corners. The white marker on the edge is the area that reacts to the cursor. The drawing is to scale for a 1920 × 1080 screen with the panel at its initial size. To change the corner in the app, right-click the menu bar icon and choose Hot Corner.",
        "search_title": ["Search without", "switching windows."],
        "search_body": "Open a new tab and start typing. Suggestions appear from the second character. Your work stays where it was, so you can copy what you found straight into it.",
        "side_title": ["Keep everyday sites", "down the side."],
        "side": [
            ("Pin", "Keeps the panel open"),
            ("Pinned sites", "Still there the next time you launch the app. ChatGPT, Google Tasks, Slack and Notion are pinned at first; right-click to remove them"),
            ("Open tabs", "Right-click a tab to pin its site. Tabs you haven’t pinned are gone when you quit"),
            ("New tab", "Opens the search field"),
        ],
        "size": "Drag the panel’s edges to resize it: 576 to 900 points wide and 600 to 1200 points tall, as far as your screen allows. It keeps that size next time.",
        "compare_title": ["How it differs from", "macOS Hot Corners"],
        "compare_intro": "macOS has its own Hot Corners, which trigger system features from the corners of the screen. Corner Peek is a separate app that works independently of them.",
        "compare_head": ("macOS Hot Corners", "Corner Peek"),
        "compare_rows": [
            ("What it does", "Triggers macOS features, such as opening Notification Center or locking the screen", "Opens a small browser for searches and web pages"),
            ("Corners", "A different action for each of the four corners", "One corner, chosen from the four"),
            ("Initial setting", "Quick Note at the bottom right", "Bottom left"),
            ("Where to set it", "System Settings → Desktop & Dock → Hot Corners", "Right-click the menu bar icon → Hot Corner"),
        ],
        "together_title": "Can I use both?",
        "together": "Yes. Corner Peek doesn’t change your macOS Hot Corners settings, and with the initial settings the two use different corners. If you give them the same corner, both may react, so it’s best to keep them apart.",
        "apple_link": ("Apple’s guide: Use hot corners on Mac", "https://support.apple.com/guide/mac-help/mchlp3000/mac"),
        "off_title": "Turning it off",
        "off": "Right-click the menu bar icon and choose Quit Corner Peek. The corner stops reacting until you launch the app again. To have it start when you log in to your Mac, turn on Launch at Login in the same menu.",
        "web_title": ["What it opens,", "and what it doesn’t do"],
        "can_title": "Works with",
        "can": [
            "Web pages that start with https, displayed with WebKit, the engine Safari uses",
            "Sites you sign in to. Safari’s sign-ins don’t carry over, so you’ll need to sign in once",
            "Sites that use the microphone, only after you allow it in the macOS prompt",
        ],
        "cannot_title": "Not supported",
        "cannot": [
            "Unencrypted pages that start with http",
            "Downloading or uploading files, and using the camera",
            "Extensions, bookmarks or a history list",
        ],
        "web_note": "Some features or sign-ins may not work on some sites. To go back a page, swipe with two fingers on the trackpad; there is no back button.",
        "data_title": ["Permissions, and", "where your data goes"],
        "perm": "Corner Peek doesn’t need Accessibility or Screen Recording access. You’ll only see a microphone prompt if a site you open tries to use the microphone.",
        "data_rows": [
            ("Corner, language, panel size and pinned sites", "Stored on your Mac"),
            ("Site cookies and sign-ins", "Stored on your Mac, separately from Safari"),
            ("What you type in the search field", "Sent to Google for searches and suggestions (from the second character)"),
            ("Domain names of the sites you open", "Sent to Google to show site icons"),
            ("Sent to the developer", "Nothing. There are no analytics or ads in the app"),
        ],
        "data_note": "At launch, the app loads the first pinned site automatically (ChatGPT at first). Sites you open receive requests just as they would from any browser.",
        "privacy_link": "Privacy Policy",
        "faq_title": "Questions and answers",
        "faq": [
            ("Which Macs does it work on?", "Macs running macOS 15 or later. There is no iPhone or iPad version."),
            ("Do I need an account?", "No. Download it from the Mac App Store and start using it."),
            ("Is there a subscription?", "No. It’s a one-time purchase, $5.99 in the US, with no in-app purchases."),
            ("The panel stays open when I move the cursor away.", "Moving the cursor away doesn’t hide it. Click outside the panel or click the menu bar icon. If it still stays open, check whether the pin at the top left is on."),
            ("Nothing happens when I move to the corner.", "Check that the Corner Peek icon is in the menu bar, and launch the app if it isn’t. If it is there, right-click it and check which corner is selected under Hot Corner."),
            ("Does it work with more than one display?", "Yes. Move the cursor to the chosen corner of any display and the panel opens on that one."),
            ("How is it different from Safari or other browser apps?", "It isn’t a replacement for Safari. It’s for a quick lookup in the middle of something else: it opens from the corner when you need it and doesn’t stay on screen when you don’t. For work that relies on bookmarks or extensions, your usual browser is the better choice."),
            ("Where is my data stored?", "Settings, pinned sites and sign-ins are stored on your Mac and are not sent to the developer. Search text and site domain names go to Google for searches and site icons."),
        ],
        "support_text": "Still stuck? Send an email.",
        "support_link": "Support",
        "end_title": ["Look it up.", "Get back to it."],
        "price_note": "Price on the US Mac App Store as of December 29, 2026. Prices vary by country, and tax may be added.",
        "legal": "Screens captured in Corner Peek 1.0.1. The page shown is the website of Nyanzoko, an iPhone app by the same developer. Corner Peek is not affiliated with ChatGPT, Google, Slack or Notion. Mac, macOS, Safari and Mac App Store are trademarks of Apple Inc.",
        "features": ["A panel that opens from one of the four screen corners", "Keyword search and URL entry", "Tabs", "Pinned sites", "Resizable panel"],
    },
    "zh-hans": {
        "locale": "zh_CN",
        "storefront": "cn",
        "price": ("38", "CNY"),
        "badge": ("在 Mac App Store 下载", 163, 48),
        "title": "Corner Peek｜从 Mac 屏幕角落打开的轻量浏览器",
        "description": "Corner Peek 是一款 Mac 菜单栏轻量浏览器。把鼠标移到屏幕角落，即可滑出面板，搜索、打开网页和访问常用网站。¥38 一次买断，需要 macOS 15 或更高版本，无需账号。",
        "skip": "跳到正文",
        "nav_label": "页内导航",
        "lang_label": "语言",
        "nav": [("how", "怎么用"), ("compare", "和系统触发角的区别"), ("data", "隐私"), ("faq", "常见问题")],
        "h1": ["隐于无形，", "触手可及。"],
        "lead": "Corner Peek 是一款 Mac 轻量浏览器。把鼠标移到屏幕角落，面板即刻滑出，可以搜索、打开网页、直达常用网站。用完在面板外点一下，它就收起来。",
        "facts": "¥38 一次买断 · macOS 15 或更高版本 · 无需账号",
        "alt_web": "Corner Peek 面板，左侧是固定网站的图标，正在显示 iPhone 应用“にゃん蔵庫”的官网",
        "alt_search": "Corner Peek 的搜索画面，输入了“东京 天气”，下方列出搜索建议",
        "how_title": ["移到角落就打开，", "点一下外面就收起"],
        "steps": [
            ("移到角落", "把鼠标推到你选的角落，面板就会滑出来，不需要快捷键，也不需要先点击。"),
            ("搜索或打开网页", "点“+”新建标签，输入关键词用 Google 搜索，输入网址直接打开网页。固定好的网站，点一下图标就到。"),
            ("在面板外点一下", "面板收起，桌面重新回到清爽状态。想让它一直开着，就点左上角的图钉。"),
        ],
        "how_note": "点击菜单栏图标，也可以打开或收起面板。",
        "corner_title": "四个角落，任选一个",
        "corners": ["左上角", "右上角", "左下角", "右下角"],
        "corner_note": "点按钮可以切换角落。边缘的白色标记是会响应鼠标的范围。图中按 1920 × 1080 的屏幕和面板的初始大小等比绘制。在应用里更改角落：右键点击菜单栏图标，选择“热角设置”。",
        "search_title": ["不切换窗口，", "当场就能搜。"],
        "search_body": "新建标签后可以直接输入，从第二个字符开始显示搜索建议。手头的窗口原样不动，查到的内容马上就能用上。",
        "side_title": ["每天要看的网站，", "放在手边。"],
        "side": [
            ("图钉", "让面板保持打开"),
            ("固定的网站", "下次启动时仍然保留。初始有 ChatGPT、Google Tasks、Slack 和 Notion，右键点击可以移除"),
            ("打开的标签页", "右键点击可以固定。没有固定的标签页，退出应用后不会保留"),
            ("新建标签", "打开搜索框"),
        ],
        "size": "拖动面板边缘可以调整大小：宽 576～900 点，高 600～1200 点，以屏幕放得下为限。下次打开时保持同样大小。",
        "compare_title": ["和 macOS 自带的", "触发角有什么区别"],
        "compare_intro": "macOS 自带“触发角”，可以在屏幕角落启动系统功能。Corner Peek 是一款独立的应用，和它各自运行。",
        "compare_head": ("macOS 触发角", "Corner Peek"),
        "compare_rows": [
            ("能做什么", "启动系统功能，例如打开通知中心、锁定屏幕", "打开一个轻量浏览器，用来搜索和看网页"),
            ("可用的角落", "四个角落可以分别设置不同功能", "从四个角落中选一个"),
            ("初始设置", "右下角是快速备忘录", "左下角"),
            ("在哪里设置", "系统设置 →“桌面与程序坞”→“触发角”", "右键点击菜单栏图标 →“热角设置”"),
        ],
        "together_title": "可以同时使用吗？",
        "together": "可以。Corner Peek 不会改动 macOS 的触发角设置，两者的初始角落也不重叠。如果选了同一个角落，两边可能都会响应，建议分开设置。",
        "apple_link": ("Apple 的说明：在 Mac 上使用触发角", "https://support.apple.com/zh-cn/guide/mac-help/mchlp3000/mac"),
        "off_title": "不想用的时候",
        "off": "右键点击菜单栏图标，选择“退出 Corner Peek”，之后移到角落就不会再打开。需要时重新启动应用即可。在同一个菜单里打开“开机自动启动”，登录 Mac 后它会自动运行。",
        "web_title": ["能打开什么，", "不支持什么"],
        "can_title": "可以打开",
        "can": [
            "以 https 开头的网页，使用和 Safari 相同的 WebKit 显示",
            "需要登录的网站。不会沿用 Safari 的登录状态，第一次需要重新登录",
            "需要麦克风的网站，在 macOS 的提示中允许后才能使用",
        ],
        "cannot_title": "暂不支持",
        "cannot": [
            "以 http 开头、未加密的网页",
            "下载和上传文件、使用摄像头",
            "扩展、书签和历史记录列表",
        ],
        "web_note": "个别网站的部分功能或登录可能无法使用。返回上一页时，在触控板上用两指轻扫；面板里没有返回按钮。",
        "data_title": ["需要什么权限，", "数据去了哪里"],
        "perm": "不需要“辅助功能”或“屏幕录制”权限。只有当你打开的网站要使用麦克风时，才会出现麦克风提示。",
        "data_rows": [
            ("角落、语言、面板大小和固定的网站", "保存在你的 Mac 本地"),
            ("网站的 Cookie 和登录状态", "保存在你的 Mac 本地，和 Safari 分开"),
            ("在搜索框里输入的文字", "发送给 Google，用于搜索和显示建议（从第二个字符开始）"),
            ("打开的网站域名", "发送给 Google，用于显示网站图标"),
            ("发送给开发者", "没有。应用内不含分析和广告"),
        ],
        "data_note": "启动时会自动加载固定栏里的第一个网站（初始是 ChatGPT）。你打开的网站会像在普通浏览器里一样收到访问请求。",
        "privacy_link": "隐私政策",
        "faq_title": "常见问题",
        "faq": [
            ("支持哪些 Mac？", "运行 macOS 15 或更高版本的 Mac。没有 iPhone 和 iPad 版本。"),
            ("需要注册账号吗？", "不需要。从 Mac App Store 下载后就能使用。"),
            ("需要按月付费吗？", "不需要。中国区 ¥38 一次买断，没有订阅，也没有应用内购买。"),
            ("鼠标移开后，面板为什么没有收起？", "只移开鼠标不会收起。请在面板外点一下，或点击菜单栏图标。如果仍然没有收起，请检查左上角的图钉是否已打开。"),
            ("移到角落没有反应怎么办？", "先看菜单栏里有没有 Corner Peek 的图标，没有就启动应用。如果有，右键点击图标，在“热角设置”里确认选的是哪个角落。"),
            ("可以在多台显示器上使用吗？", "可以。把鼠标移到任意一台显示器的对应角落，面板就会在那块屏幕上打开。"),
            ("和 Safari 或其他浏览器有什么区别？", "它不是用来代替 Safari 的，而是为工作中途的临时搜索准备的：需要时从角落打开，不用时不占屏幕。需要书签或扩展的工作，还是用平时的浏览器更合适。"),
            ("数据保存在哪里？", "设置、固定的网站和登录状态保存在你的 Mac 本地，不会发送给开发者。搜索框里的文字和网站域名会发送给 Google，用于搜索和显示网站图标。"),
        ],
        "support_text": "没有解决？请发邮件告诉我们。",
        "support_link": "技术支持",
        "end_title": ["把 Corner Peek", "放进菜单栏"],
        "price_note": "价格为中国区 Mac App Store 售价（截至 2026 年 12 月 29 日），其他地区价格不同。",
        "legal": "画面使用 Corner Peek 1.0.1 截取。显示的页面是同一开发者的 iPhone 应用“にゃん蔵庫”的官网。本应用与 ChatGPT、Google、Slack、Notion 的提供方没有关联。Mac、macOS、Safari 和 Mac App Store 是 Apple Inc. 的商标。",
        "features": ["从屏幕四个角落之一打开的面板", "关键词搜索和网址输入", "多标签浏览", "固定常用网站", "可调整的面板大小"],
    },
}


def spans(lines: list[str], lang: str) -> str:
    return (" " if lang == "en" else "").join(f"<span>{escape(line)}</span>" for line in lines)


def store_url(copy: dict) -> str:
    return f"https://apps.apple.com/{copy['storefront']}/app/id{APP_STORE_ID}?{APP_STORE_QUERY}"


def head_links() -> str:
    links = [
        f'<link rel="alternate" hreflang="{HTML_LANG[code]}" href="{BASE_URL}{code}/">' for code in LANGUAGES
    ]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{BASE_URL}ja/">')
    return "\n".join(links)


def structured_data(lang: str, copy: dict) -> str:
    price, currency = copy["price"]
    data = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "Corner Peek",
        "description": copy["lead"],
        "url": f"{BASE_URL}{lang}/",
        "inLanguage": HTML_LANG[lang],
        "image": f"{BASE_URL}assets/icon.png",
        "screenshot": [f"{BASE_URL}assets/shots/{lang}-web.webp", f"{BASE_URL}assets/shots/{lang}-search.webp"],
        "applicationCategory": "BrowserApplication",
        "operatingSystem": "macOS 15.0 or later",
        "installUrl": store_url(copy),
        "featureList": copy["features"],
        "offers": {"@type": "Offer", "price": price, "priceCurrency": currency, "url": store_url(copy)},
        "author": {"@type": "Person", "name": "SHIFENG ZHANG"},
    }
    return json.dumps(data, ensure_ascii=False, indent=1)


def render(lang: str, prefix: str) -> str:
    c = COPY[lang]
    e = escape
    url = f"{BASE_URL}{lang}/"
    asset = f"{prefix}assets"
    support = f"{prefix}support.html?lang={lang.split('-')[0]}"
    privacy = f"{prefix}privacy.html?lang={lang.split('-')[0]}"
    badge_alt, badge_w, badge_h = c["badge"]
    badge = (
        f'<a class="store-button" href="{e(store_url(c))}">'
        f'<img src="{asset}/badges/mac-app-store-{lang}.svg" width="{badge_w}" height="{badge_h}" alt="{e(badge_alt)}"></a>'
    )
    nav = "".join(f'<a href="#{i}">{e(t)}</a>' for i, t in c["nav"])
    langs = "".join(
        f'<a href="{prefix}{code}/" lang="{HTML_LANG[code]}" hreflang="{HTML_LANG[code]}"'
        f'{" aria-current=" + chr(34) + "true" + chr(34) if code == lang else ""}>{name}</a>'
        for code, name in LANGUAGES.items()
    )
    steps = "".join(f"<li><h3>{e(t)}</h3><p>{e(b)}</p></li>" for t, b in c["steps"])
    corner_ids = ["tl", "tr", "bl", "br"]
    radios = "".join(
        f'<input type="radio" name="corner" id="{i}" aria-label="{e(t)}"{" checked" if i == "bl" else ""}>'
        for i, t in zip(corner_ids, c["corners"])
    )
    labels = "".join(f'<label class="{i}" for="{i}">{e(t)}</label>' for i, t in zip(corner_ids, c["corners"]))
    side = "".join(f"<div><dt>{e(t)}</dt><dd>{e(b)}</dd></div>" for t, b in c["side"])
    a, b = c["compare_head"]
    rows = "".join(
        f'<tr><th scope="row">{e(k)}</th><td data-label="{e(a)}">{e(x)}</td><td data-label="{e(b)}">{e(y)}</td></tr>'
        for k, x, y in c["compare_rows"]
    )
    can = "".join(f"<li>{e(t)}</li>" for t in c["can"])
    cannot = "".join(f"<li>{e(t)}</li>" for t in c["cannot"])
    data = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in c["data_rows"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(t)}</p></details>\n" for q, t in c["faq"])
    link_text, link_url = c["apple_link"]
    # Guide articles exist in Japanese only (landing-page/ja/guide/).
    guide = f'<p><a href="{prefix}ja/guide/hot-corners/">ホットコーナーの設定とおすすめの使い方</a></p>' if lang == "ja" else ""
    guide_index = f'<a href="{prefix}ja/guide/">ガイド</a>' if lang == "ja" else ""

    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c['title'])}</title>
<meta name="description" content="{e(c['description'])}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{url}">
{head_links()}
<meta name="theme-color" content="#0a5fe0">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Corner Peek">
<meta property="og:locale" content="{c['locale']}">
<meta property="og:title" content="{e(c['title'])}">
<meta property="og:description" content="{e(c['description'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE_URL}assets/og-{lang}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(c['alt_web'])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{asset}/icon-64.png">
<link rel="apple-touch-icon" href="{asset}/icon-180.png">
<link rel="manifest" href="{prefix}site.webmanifest">
<link rel="stylesheet" href="{prefix}home.css">
<script type="application/ld+json">
{structured_data(lang, c)}
</script>
</head>
<body>
<a class="skip" href="#main">{e(c['skip'])}</a>
<header class="bar">
<a class="brand" href="{prefix}{lang}/"><img src="{asset}/icon-64.png" width="22" height="22" alt="">Corner Peek</a>
<nav class="sections" aria-label="{e(c['nav_label'])}">{nav}</nav>
<nav class="langs" aria-label="{e(c['lang_label'])}">{langs}</nav>
</header>
<main id="main">
<section class="desk">
<div class="copy">
<h1>{spans(c['h1'], lang)}</h1>
<p class="lead">{e(c['lead'])}</p>
{badge}
<p class="facts">{e(c['facts'])}</p>
</div>
<i class="zone" aria-hidden="true"></i>
<img class="panel" src="{asset}/shots/{lang}-web.webp" width="528" height="750" alt="{e(c['alt_web'])}" fetchpriority="high">
</section>

<section id="how"><div class="wrap how">
<div>
<h2>{spans(c['how_title'], lang)}</h2>
<ol class="steps">{steps}</ol>
<p class="note">{e(c['how_note'])}</p>
</div>
<fieldset class="corners">
<legend>{e(c['corner_title'])}</legend>
{radios}
{labels}
<div class="screen"><i class="zone" aria-hidden="true"></i><img src="{asset}/shots/{lang}-web.webp" width="528" height="750" alt="" loading="lazy"></div>
<p class="note">{e(c['corner_note'])}</p>
</fieldset>
</div></section>

<section class="tint"><div class="wrap search">
<div>
<h2>{spans(c['search_title'], lang)}</h2>
<p>{e(c['search_body'])}</p>
</div>
<div class="crop"><img src="{asset}/shots/{lang}-search.webp" width="528" height="750" alt="{e(c['alt_search'])}" loading="lazy"></div>
</div>
<div class="wrap side">
<h2>{spans(c['side_title'], lang)}</h2>
<div class="rail"><img src="{asset}/shots/sidebar.webp" width="56" height="640" alt="" loading="lazy"><dl>{side}</dl></div>
<p>{e(c['size'])}</p>
</div></section>

<section id="compare"><div class="wrap">
<h2>{spans(c['compare_title'], lang)}</h2>
<p class="intro">{e(c['compare_intro'])}</p>
<table><thead><tr><td></td><th scope="col">{e(a)}</th><th scope="col">{e(b)}</th></tr></thead><tbody>{rows}</tbody></table>
<div class="pair">
<div><h3>{e(c['together_title'])}</h3><p>{e(c['together'])}</p><p><a href="{link_url}">{e(link_text)}</a></p>{guide}</div>
<div><h3>{e(c['off_title'])}</h3><p>{e(c['off'])}</p></div>
</div>
</div></section>

<section class="tint" id="web"><div class="wrap">
<h2>{spans(c['web_title'], lang)}</h2>
<div class="pair lists">
<div><h3>{e(c['can_title'])}</h3><ul>{can}</ul></div>
<div><h3>{e(c['cannot_title'])}</h3><ul>{cannot}</ul></div>
</div>
<p class="note">{e(c['web_note'])}</p>
</div></section>

<section id="data"><div class="wrap">
<h2>{spans(c['data_title'], lang)}</h2>
<p class="intro">{e(c['perm'])}</p>
<dl class="flow">{data}</dl>
<p class="note">{e(c['data_note'])} <a href="{privacy}">{e(c['privacy_link'])}</a></p>
</div></section>

<section class="tint" id="faq"><div class="wrap">
<h2>{e(c['faq_title'])}</h2>
<div class="faq">
{faq}</div>
<p class="note">{e(c['support_text'])} <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a></p>
</div></section>

<section class="desk end">
<div class="copy">
<h2>{spans(c['end_title'], lang)}</h2>
{badge}
<p class="facts">{e(c['facts'])}</p>
</div>
<i class="zone" aria-hidden="true"></i>
<img class="panel" src="{asset}/shots/{lang}-search.webp" width="528" height="750" alt="" loading="lazy">
</section>
</main>
<footer><div class="wrap">
<p class="links">{guide_index}<a href="{support}">{e(c['support_link'])}</a><a href="{privacy}">{e(c['privacy_link'])}</a><a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a></p>
<p>{e(c['price_note'])}</p>
<p>{e(c['legal'])}</p>
<p>© 2026 SHIFENG ZHANG</p>
</div></footer>
</body>
</html>
"""


def outputs() -> dict[Path, str]:
    pages = {LANDING_DIR / lang / "index.html": render(lang, "../") for lang in LANGUAGES}
    # The root shows the Japanese homepage; its canonical URL is /ja/.
    pages[LANDING_DIR / "index.html"] = render("ja", "")
    return pages


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="Fail if the committed HTML differs from the generated HTML")
    args = parser.parse_args()

    stale = []
    for path, html in outputs().items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != html:
                stale.append(str(path.relative_to(ROOT)))
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")
        print(f"Wrote {path.relative_to(ROOT)}")

    if stale:
        print(f"Stale landing pages, run script/build_landing_pages.py: {', '.join(stale)}", file=sys.stderr)
        return 1
    if args.check:
        print("Landing pages are up to date")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
