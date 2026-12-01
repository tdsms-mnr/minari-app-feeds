#!/usr/bin/env python3
"""Backlabel の公式ページ（英・日・韓）。型は apps/_lp.py。
文言の出どころ＝ASC の店頭説明文・プロモーション文（1.0・2026-11-30 取得）と、旧サポートページのよくある質問。
値段＝ASC（2026-11-30：$5.99／¥1,000／₩9,900）。画面＝~/Backlabel/store/raw（言語ごと）。
プライバシーポリシーは英・日だけ＝韓国語ページからは英語版へ（旧サポートページと同じ）。
使い方：python3 apps/backlabel/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Backlabel の Palette（セージの地 #D9DED6・札 #FAFAF7・墨 #2E332E・副 #6F776F・深緑 #56685A・罫 #E6E8E3・カメラの地 #2B302B）
# アプリは明るい地だけ＝ダークモードでも同じ色（色を作らない）
LIGHT = {"bezel": "#2B302B", "bg": "#D9DED6", "surface": "#FAFAF7", "ink": "#2E332E", "dim": "#6F776F", "track": "#E6E8E3", "accent": "#56685A"}
APP = dict(
    slug="backlabel", name="Backlabel", app_id="6840280601", privacy="backlabel", category="LifestyleApplication",
    usd="5.99", usd_label="$5.99", jpy_label="¥1,000", krw_label="₩9,900",
    ios={"en": "iOS 18 or later", "ja": "iOS 18以降", "ko": "iOS 18 이상"},
    light=LIGHT, dark=LIGHT,
    xapps=["savebar", "kotoba", "mantel", "bookspine", "datto"],
)

T = {
    "en": dict(
        title="Backlabel — read Japanese and Korean ingredient lists in English (J-Beauty & K-Beauty)",
        desc="Photograph the back of a Japanese or Korean bottle. Backlabel lists every ingredient in English, in the order the label gives them, and says what each one does. No scores, no ratings.",
        h1='<span class="lead">Japanese and Korean labels,</span> <span class="nb">read in English.</span>',
        sub="Photograph the back of a Japanese or Korean bottle. Backlabel lists every ingredient in English, in the order the label gives them, and says what each one does.",
        facts=["No scores", "No ads", "No account"],
        hero_shot="result", hero_alt="A Japanese toner label read in English in Backlabel",
        statement='<span class="lead">There are no scores and no ratings.</span> Backlabel tells you what the label says, not whether a product is good.',
        splits=[
            ("detail", '<span class="lead">Each ingredient,</span> <span class="nb">and what it does.</span>',
             "Japanese, Korean and English ingredient lists. Japanese quasi-drug names are matched to the names you know (ニコチン酸アミド is niacinamide). Directions and warnings are translated on your iPhone."),
            ("fix", '<span class="lead">Not sure?</span> <span class="nb">It says so.</span>',
             "A blurry or unfamiliar name is marked “Not sure yet” instead of guessed. Pick from the possible matches, or type the name yourself."),
            ("list_result", '<span class="lead">Mark what you avoid.</span>',
             "Add ingredients to My list, and they are marked on every label you read. Keep your own note on any ingredient."),
        ],
        free_note="No ads. No account.",
        free_items=["Read as many labels as you like", "My list and notes", "Keep up to 10 labels on your shelf"],
        pro_note="One-time purchase, no subscription.",
        pro_items=["Keep every label", "Compare two labels side by side", "Search your shelf by ingredient"],
        faq=[
            ("Where are my labels stored?", "Only on your iPhone. There is no account. See the {priv}."),
            ("An ingredient says “Not sure yet”.", "Backlabel does not guess. Tap it, then pick one of the possible matches, or tap Type and enter the name."),
            ("The directions are not translated.", "Translation runs on your iPhone (iOS 18 or later). The first time, iOS may need to download the language. Connect to the internet and open the label again."),
            ("I bought Pro on another iPhone.", "Tap the gear on the camera screen, then tap Restore purchase."),
            ("Is this medical advice?", "No. Backlabel explains what is written on a label. If you have an allergy or a skin condition, ask a doctor or pharmacist."),
            ("Where do the ingredient names come from?", "European Commission CosIng (CC BY 4.0), Ministry of Food and Drug Safety (Korea), Ministry of Health, Labour and Welfare (Japan), Wikidata."),
            ("How can I contact you?", "Email minariapps@gmail.com."),
        ],
        closing='<span class="lead">No account,</span> no ads, no subscription.',
    ),
    "ja": dict(
        title="Backlabel — 韓国コスメ・海外コスメの全成分を日本語で（成分表を撮って読む・買い切り）",
        desc="韓国コスメや海外コスメの裏のラベルを撮ると、全成分をラベルの順に日本語で並べて、ひとつずつ何のための成分かを添えます。点数や評価はつけません。",
        h1='<span class="lead">韓国コスメの成分表を、</span><span class="nb">日本語で。</span>',
        sub="韓国コスメや海外コスメの裏のラベルを撮ると、全成分をラベルの順に日本語で並べて、ひとつずつ何のための成分かを添えます。",
        facts=["点数なし", "広告なし", "アカウント不要"],
        hero_shot="result", hero_alt="Backlabelで韓国の化粧水のラベルを日本語で読んだところ",
        statement='<span class="lead">点数や評価はつけません。</span>製品の良し悪しではなく、ラベルに何が書いてあるかを伝えます。',
        splits=[
            ("detail", '<span class="lead">成分ごとに、</span><span class="nb">何のための成分かを一言で。</span>',
             "韓国語・英語・日本語の全成分表を読めます。토너（化粧水）のような種類の名前も分かります。使い方と注意書きは、iPhoneの中で翻訳します。"),
            ("fix", '<span class="lead">自信がない成分は、</span><span class="nb">そう出す。</span>',
             "かすれた文字や見慣れない名前は、当て推量で埋めずに「未確定」と出します。候補から選ぶか、名前を入力して直せます。"),
            ("list_result", '<span class="lead">避けたい成分に印を。</span>',
             "マイリストに入れた成分は、どのラベルを読んでも印が付きます。成分ごとに自分用のメモも残せます。"),
        ],
        free_note="広告なし・アカウント不要。",
        free_items=["ラベルを読むのは何枚でも", "マイリストとメモ", "保存は10枚まで"],
        pro_note="買い切り・サブスクなし。",
        pro_items=["ラベルを何枚でも保存", "2つのラベルをくらべる", "保存したラベルを成分で探す"],
        faq=[
            ("保存したラベルはどこにありますか", "iPhoneの中だけです。アカウントはありません。{priv}もご覧ください。"),
            ("成分が「未確定」と出ます", "当て推量で埋めないためです。その成分を押して候補から選ぶか、「入力」を押して名前を入れてください。"),
            ("使い方の文が翻訳されません", "翻訳はiPhoneの中で行います（iOS 18以降）。はじめてのときは、iOSが言語をダウンロードすることがあります。インターネットにつないで、ラベルを開き直してください。"),
            ("別のiPhoneでProを買いました", "カメラの画面の歯車を押して、「購入を復元」を押してください。"),
            ("医療の助言として使えますか", "いいえ。ラベルに書いてあることを説明するアプリです。アレルギーや肌の病気がある方は、医師や薬剤師に相談してください。"),
            ("成分の名前の出どころは", "欧州委員会CosIng（CC BY 4.0）、韓国 食品医薬品安全処、厚生労働省、Wikidataです。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。"),
        ],
        closing='<span class="lead">アカウントなし、</span>広告なし、サブスクなし。',
    ),
    "ko": dict(
        title="Backlabel — 일본 화장품·해외 화장품 전성분을 한국어로 (성분표를 찍어서 읽기)",
        desc="일본 화장품이나 해외 화장품 뒷면의 라벨을 찍으면, 전성분을 라벨에 적힌 순서대로 한국어로 보여주고 성분마다 무슨 역할인지 알려줘요. 점수나 평가는 매기지 않아요.",
        h1='<span class="lead">일본 화장품 성분표를,</span> <span class="nb">한국어로.</span>',
        sub="일본 화장품이나 해외 화장품 뒷면의 라벨을 찍으면, 전성분을 라벨에 적힌 순서대로 한국어로 보여주고 성분마다 무슨 역할인지 알려줘요.",
        facts=["점수 없음", "광고 없음", "계정 없음"],
        hero_shot="result", hero_alt="Backlabel에서 일본 화장수 라벨을 한국어로 읽은 화면",
        statement='<span class="lead">점수나 평가는 매기지 않아요.</span> 제품이 좋은지 나쁜지가 아니라, 라벨에 무엇이 적혀 있는지를 알려줘요.',
        splits=[
            ("detail", '<span class="lead">성분마다,</span> <span class="nb">무슨 역할인지 한 줄로.</span>',
             "일본어·영어·한국어 전성분표를 읽어요. 일본 의약부외품 이름도 익숙한 이름으로 보여줘요 (ニコチン酸アミド는 나이아신아마이드). 사용법과 주의사항은 iPhone 안에서 번역해요."),
            ("fix", '<span class="lead">확실하지 않으면</span> <span class="nb">그렇게 알려줘요.</span>',
             "흐릿하거나 낯선 이름은 짐작으로 채우지 않고 ‘미확정’으로 표시해요. 후보에서 고르거나 이름을 직접 입력해서 고칠 수 있어요."),
            ("list_result", '<span class="lead">피하고 싶은 성분에 표시.</span>',
             "내 리스트에 넣은 성분은 어떤 라벨을 읽어도 표시돼요. 성분마다 나만의 메모도 남길 수 있어요."),
        ],
        free_note="광고 없음 · 계정 없음.",
        free_items=["라벨 읽기는 제한 없이", "내 리스트와 메모", "저장은 10개까지"],
        pro_note="한 번 결제 · 구독 아님.",
        pro_items=["라벨 무제한 저장", "라벨 두 개를 나란히 비교", "저장한 라벨을 성분으로 찾기"],
        faq=[
            ("저장한 라벨은 어디에 있나요?", "iPhone 안에만 있어요. 계정은 없어요. {priv}(영어)도 확인해 주세요."),
            ("성분이 ‘미확정’으로 나와요.", "짐작으로 채우지 않기 때문이에요. 그 성분을 눌러 후보에서 고르거나, ‘입력’을 눌러 이름을 넣어 주세요."),
            ("사용법이 번역되지 않아요.", "번역은 iPhone 안에서 해요(iOS 18 이상). 처음에는 iOS가 언어를 내려받을 수 있어요. 인터넷에 연결한 뒤 라벨을 다시 열어 주세요."),
            ("다른 iPhone에서 Pro를 샀어요.", "카메라 화면의 톱니바퀴를 누르고 ‘구매 복원’을 눌러 주세요."),
            ("의료 조언으로 써도 되나요?", "아니요. 라벨에 적힌 내용을 설명하는 앱이에요. 알레르기나 피부 질환이 있다면 의사나 약사와 상담해 주세요."),
            ("성분 이름은 어디서 가져오나요?", "유럽연합 집행위원회 CosIng (CC BY 4.0), 식품의약품안전처, 일본 후생노동성, Wikidata예요."),
            ("문의는 어디로 하나요?", "minariapps@gmail.com으로 메일 주세요."),
        ],
        closing='<span class="lead">계정 없이,</span> 광고 없이, 구독 없이.',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
