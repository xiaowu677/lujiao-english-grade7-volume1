#!/usr/bin/env python3
"""Build the Unit 4 full and key-word variants from the 2.1 page."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "outputs" / "v2.1" / "index.html"


def word(en, zh, ipa, pos, group):
    return {"en": en, "zh": zh, "ipa": ipa, "pos": pos, "group": group}


FULL_WORDS = [
    word("biology", "生物学", "/baɪˈɒlədʒi/", "n.", "subjects"),
    word("IT", "信息技术", "/ˌaɪ ˈtiː/", "n.", "subjects"),
    word("geography", "地理", "/dʒiˈɒɡrəfi/", "n.", "subjects"),
    word("history", "历史", "/ˈhɪstri/", "n.", "subjects"),
    word("boring", "乏味的", "/ˈbɔːrɪŋ/", "adj.", "adjectives"),
    word("useful", "有用的", "/ˈjuːsfl/", "adj.", "adjectives"),
    word("exciting", "令人激动的", "/ɪkˈsaɪtɪŋ/", "adj.", "adjectives"),
    word("past", "过去", "/pɑːst/", "n. & adj.", "learning"),
    word("good with", "善于应付", "-", "短语", "skills"),
    word("number", "数字", "/ˈnʌmbə(r)/", "n.", "learning"),
    word("help sb with", "帮助某人做", "-", "短语", "skills"),
    word("reason", "原因", "/ˈriːzn/", "n.", "learning"),
    word("listen to", "倾听", "-", "短语", "skills"),
    word("good at", "擅长", "-", "短语", "skills"),
    word("remember", "记住", "/rɪˈmembə(r)/", "v.", "learning"),
    word("as", "如同；作为", "/æz; əz/", "prep. & conj.", "learning"),
    word("AM", "上午", "-", "缩写", "time"),
    word("PM", "下午", "-", "缩写", "time"),
    word("French", "法语", "/frentʃ/", "n. & adj.", "arts"),
    word("excellent", "优秀的", "/ˈeksələnt/", "adj.", "adjectives"),
    word("instrument", "乐器", "/ˈɪnstrəmənt/", "n.", "arts"),
    word("singer", "歌手", "/ˈsɪŋə(r)/", "n.", "arts"),
    word("future", "未来", "/ˈfjuːtʃə(r)/", "n.", "time"),
    word("in the future", "将来", "-", "短语", "time"),
    word("term", "学期", "/tɜːm/", "n.", "learning"),
    word("work out", "计算出", "-", "短语", "learning"),
    word("problem", "难题", "/ˈprɒbləm/", "n.", "learning"),
    word("in class", "课堂上", "-", "短语", "learning"),
    word("magic", "魔法", "/ˈmædʒɪk/", "n. & adj.", "learning"),
    word("life", "生活", "/laɪf/", "n.", "learning"),
    word("scientist", "科学家", "/ˈsaɪəntɪst/", "n.", "learning"),
    word("Baker", "贝克", "/ˈbeɪkə(r)/", "专有名词", "people"),
    word("Mike", "迈克", "/maɪk/", "专有名词", "people"),
    word("Davis", "戴维斯", "/ˈdeɪvɪs/", "专有名词", "people"),
    word("Canada", "加拿大", "/ˈkænədə/", "专有名词", "places"),
]

KEY_ENGLISH = {
    "biology",
    "IT",
    "geography",
    "history",
    "boring",
    "useful",
    "exciting",
    "past",
    "number",
    "reason",
    "remember",
    "as",
    "French",
    "excellent",
    "instrument",
    "singer",
    "future",
    "term",
    "problem",
    "magic",
    "life",
    "scientist",
}

KEY_WORDS = [item for item in FULL_WORDS if item["en"] in KEY_ENGLISH]


CONTENT = {
    "biology": (
        "Mr. Li teaches {{word}} in the science lab.",
        "李老师在科学实验室教生物学。",
        "We learn about plants and animals in {{word}}.",
        "我们在{{word}}课上学习植物和动物。",
    ),
    "IT": (
        "In {{word}} class, Mia learns to use a computer.",
        "在信息技术课上，米娅学习使用电脑。",
        "Tom uses a computer to make a poster in {{word}}.",
        "汤姆在{{word}}课上用电脑制作海报。",
    ),
    "geography": (
        "We look at a world map in {{word}} class.",
        "我们在地理课上看世界地图。",
        "Mr. Brown shows us mountains and rivers in {{word}}.",
        "布朗老师在{{word}}课上给我们看山脉和河流。",
    ),
    "history": (
        "We learn about people in the {{word}} lesson.",
        "我们在历史课了解过去的人们。",
        "Old photos help Mia understand {{word}}.",
        "老照片帮助米娅了解{{word}}。",
    ),
    "boring": (
        "History is not {{word}} when we play a game.",
        "当我们玩游戏时，历史课并不乏味。",
        "The long film has no action, so it is {{word}}.",
        "这部长电影没有动作情节，所以很{{word}}。",
    ),
    "useful": (
        "The dictionary is {{word}} for learning new words.",
        "词典对学习新单词很有用。",
        "This app helps Mia with her homework. It is {{word}}.",
        "这个应用帮助米娅完成作业，它很{{word}}。",
    ),
    "exciting": (
        "The basketball game is very {{word}}.",
        "这场篮球赛非常令人激动。",
        "A trip to the science museum is {{word}}.",
        "去科学博物馆的旅行很{{word}}。",
    ),
    "past": (
        "We talk about life in the {{word}}.",
        "我们谈论过去的生活。",
        "Old photos show the {{word}}.",
        "老照片展现了{{word}}。",
    ),
    "good with": (
        "Mia is {{word}} numbers and finishes the puzzle quickly.",
        "米娅善于应付数字，很快就完成了拼图。",
        "Tom is {{word}} small children and reads to them.",
        "汤姆{{word}}小朋友，会读书给他们听。",
    ),
    "number": (
        "Write the answer as a {{word}}.",
        "把答案写成一个数字。",
        "Seven is my favourite {{word}}.",
        "七是我最喜欢的{{word}}。",
    ),
    "help sb with": (
        "We use the phrase {{word}} when one person helps another do something.",
        "当一个人帮助另一个人做某事时，我们会用到短语“帮助某人做”。",
        "The phrase for helping somebody do something is {{word}}.",
        "表示帮助某人做某事的短语是{{word}}。",
    ),
    "reason": (
        "Mia gives a good {{word}} for being late.",
        "米娅为迟到给出了一个很好的理由。",
        "There is a good {{word}} to read every day.",
        "每天阅读有一个很好的{{word}}。",
    ),
    "listen to": (
        "We {{word}} the teacher in class.",
        "我们在课堂上倾听老师讲话。",
        "At bedtime, the children {{word}} a story.",
        "睡前，孩子们会{{word}}故事。",
    ),
    "good at": (
        "Lily is {{word}} art.",
        "莉莉擅长美术。",
        "Mia is {{word}} solving maths problems.",
        "米娅{{word}}解决数学难题。",
    ),
    "remember": (
        "I {{word}} to bring my book.",
        "我记得带上我的书。",
        "Can you {{word}} his name?",
        "你能{{word}}他的名字吗？",
    ),
    "as": (
        "Mia uses a pencil {{word}} a tool.",
        "米娅把铅笔当作工具使用。",
        "People see the Great Wall {{word}} a symbol of China.",
        "人们把长城{{word}}中国的象征。",
    ),
    "AM": (
        "The class starts at nine in the {{word}}.",
        "课程在上午九点开始。",
        "The sun rises in the {{word}}.",
        "太阳在{{word}}升起。",
    ),
    "PM": (
        "The football game begins at four in the {{word}}.",
        "足球赛在下午四点开始。",
        "We finish school in the {{word}}.",
        "我们在{{word}}放学。",
    ),
    "French": (
        "Mia learns {{word}} at school.",
        "米娅在学校学习法语。",
        "Bonjour is a {{word}} word.",
        "Bonjour 是一个{{word}}单词。",
    ),
    "excellent": (
        "Mia gets an {{word}} grade in biology.",
        "米娅的生物成绩很优秀。",
        "The singer sounds {{word}}.",
        "这位歌手唱得很{{word}}。",
    ),
    "instrument": (
        "The guitar is my favourite {{word}}.",
        "吉他是我最喜欢的乐器。",
        "Can you play a musical {{word}}?",
        "你会演奏一种{{word}}吗？",
    ),
    "singer": (
        "The {{word}} sings a song on stage.",
        "歌手在台上唱一首歌。",
        "Mia wants to become a famous {{word}}.",
        "米娅想成为一名著名的{{word}}。",
    ),
    "future": (
        "Mia thinks about her {{word}} job.",
        "米娅想着自己未来的工作。",
        "No one knows what the {{word}} will bring.",
        "没有人知道{{word}}会带来什么。",
    ),
    "in the future": (
        "Mia wants to be a scientist {{word}}.",
        "米娅将来想成为一名科学家。",
        "Robots may help us more {{word}}.",
        "机器人{{word}}可能会更多地帮助我们。",
    ),
    "term": (
        "We have a test at the end of the {{word}}.",
        "我们在学期末有一场考试。",
        "The new {{word}} starts in September.",
        "新{{word}}在九月开始。",
    ),
    "work out": (
        "Mia can {{word}} the maths problem.",
        "米娅能计算出这道数学题。",
        "Let's {{word}} how much money we need.",
        "让我们{{word}}需要多少钱。",
    ),
    "problem": (
        "The maths {{word}} is hard, but Mia keeps trying.",
        "这道数学难题很难，但米娅一直在尝试。",
        "Tom asks his teacher for help with a {{word}}.",
        "汤姆请老师帮助解决一个{{word}}。",
    ),
    "in class": (
        "Please listen carefully {{word}}.",
        "请在课堂上认真倾听。",
        "Mia answers a question {{word}}.",
        "米娅在{{word}}回答了一个问题。",
    ),
    "magic": (
        "The book is full of {{word}} and wonder.",
        "这本书充满魔法和奇妙。",
        "The show makes a rabbit disappear with {{word}}.",
        "这场表演用{{word}}让兔子消失了。",
    ),
    "life": (
        "The scientist studies plant {{word}}.",
        "科学家研究植物生命。",
        "Music is an important part of Mia's {{word}}.",
        "音乐是米娅{{word}}中的重要部分。",
    ),
    "scientist": (
        "The {{word}} studies animals in the rainforest.",
        "这位科学家在雨林研究动物。",
        "Mia wants to become a {{word}}.",
        "米娅想成为一名{{word}}。",
    ),
    "Baker": (
        "Mr. {{word}} teaches history at school.",
        "贝克先生在学校教历史。",
        "{{word}} shows the class a map of Canada.",
        "{{word}}给全班看一张加拿大地图。",
    ),
    "Mike": (
        "{{word}} plays the guitar in the music room.",
        "迈克在音乐教室弹吉他。",
        "{{word}} is good with numbers.",
        "{{word}}善于应付数字。",
    ),
    "Davis": (
        "Ms. {{word}} sings with the school band.",
        "戴维斯女士和校乐队一起唱歌。",
        "{{word}} teaches French on Monday.",
        "{{word}}在星期一教法语。",
    ),
    "Canada": (
        "Mia's teacher shows a map of {{word}}.",
        "米娅的老师展示了一张加拿大地图。",
        "{{word}} is far away from China.",
        "{{word}}离中国很远。",
    ),
}


FULL_SCENES = [
    {
        "id": 1,
        "title": "新学期课程",
        "subtitle": "A busy day of new subjects",
        "wordEns": [
            "biology",
            "IT",
            "geography",
            "history",
            "boring",
            "useful",
            "exciting",
            "past",
            "good with",
        ],
        "story": (
            "At the start of the new term, Mia has biology, IT, geography and "
            "history. She finds boring lessons difficult, but she thinks science "
            "is useful and exciting. In the past, she did not like school; now "
            "she is good with new ideas."
        ),
        "storyZh": (
            "新学期开始时，米娅要上生物、信息技术、地理和历史课。她觉得乏味的课很难，"
            "但她认为科学既有用又令人激动。过去她不喜欢学校，现在她很善于接受新想法。"
        ),
    },
    {
        "id": 2,
        "title": "学习小宇宙",
        "subtitle": "Questions, answers and practice",
        "wordEns": [
            "number",
            "help sb with",
            "reason",
            "listen to",
            "good at",
            "remember",
            "as",
            "AM",
            "PM",
        ],
        "story": (
            "Mia writes down a number and asks the teacher for a reason. The "
            "phrase help sb with means to help someone do something. She will "
            "listen to every question and is good at solving puzzles. She must "
            "remember the rule as she works from AM to PM."
        ),
        "storyZh": (
            "米娅写下一个数字，并请老师说明原因。短语 help sb with 表示帮助某人做某事。"
            "她会倾听每一个问题，也很擅长解谜。从上午到下午，她都必须记住这条规则。"
        ),
    },
    {
        "id": 3,
        "title": "未来的舞台",
        "subtitle": "Music, French and big dreams",
        "wordEns": [
            "French",
            "excellent",
            "instrument",
            "singer",
            "future",
            "in the future",
            "term",
            "work out",
            "problem",
        ],
        "story": (
            "Mia learns French after school. She thinks the singer and the "
            "instrument sound excellent. In the future, she hopes to be a singer. "
            "This term she will work out every problem with practice."
        ),
        "storyZh": (
            "米娅放学后学习法语。她觉得歌手和乐器的声音都很优秀。将来，她希望成为歌手。"
            "这个学期，她会通过练习计算出每一道难题。"
        ),
    },
    {
        "id": 4,
        "title": "科学魔法课",
        "subtitle": "A surprising class with friends",
        "wordEns": [
            "in class",
            "magic",
            "life",
            "scientist",
            "Baker",
            "Mike",
            "Davis",
            "Canada",
        ],
        "story": (
            "in class, Mia watches a scientist do a magic trick about life. "
            "Baker, Mike and Davis are amazed. Canada is far away, but science "
            "brings the class together."
        ),
        "storyZh": (
            "课堂上，米娅看一位科学家表演关于生命的魔术。贝克、迈克和戴维斯都很惊讶。"
            "加拿大虽然很远，但科学让全班走到了一起。"
        ),
    },
]


KEY_SCENES = [
    {
        "id": 1,
        "title": "课程新发现",
        "subtitle": "From boring to exciting",
        "wordEns": [
            "biology",
            "IT",
            "geography",
            "history",
            "boring",
            "useful",
            "exciting",
            "past",
        ],
        "story": (
            "At the start of a new course, Mia studies biology, IT, geography "
            "and history. She once thought learning was boring; now she finds "
            "science useful and exciting. In the past, she was quiet, but today "
            "she shares ideas."
        ),
        "storyZh": (
            "在新课程开始时，米娅学习生物、信息技术、地理和历史。她曾觉得学习很乏味，"
            "现在她觉得科学既有用又令人激动。过去她很安静，但今天她会分享自己的想法。"
        ),
    },
    {
        "id": 2,
        "title": "思考与记忆",
        "subtitle": "Find the answer and remember it",
        "wordEns": ["number", "reason", "remember", "as"],
        "story": (
            "Mia writes down a number and gives a reason for her answer. She can "
            "remember each rule and uses a map as a guide."
        ),
        "storyZh": (
            "米娅写下一个数字，并说明答案的理由。她能记住每条规则，并把地图当作向导。"
        ),
    },
    {
        "id": 3,
        "title": "音乐与未来",
        "subtitle": "Practice makes an excellent performer",
        "wordEns": [
            "French",
            "excellent",
            "instrument",
            "singer",
            "future",
            "term",
        ],
        "story": (
            "This term Mia learns French and plays an instrument. She thinks the "
            "singer sounds excellent. In the future, Mia hopes to sing on a big "
            "stage."
        ),
        "storyZh": (
            "这个学期，米娅学习法语并演奏一种乐器。她觉得那位歌手唱得很优秀。"
            "未来，米娅希望在大舞台上唱歌。"
        ),
    },
    {
        "id": 4,
        "title": "科学魔法",
        "subtitle": "A curious discovery about life",
        "wordEns": ["problem", "magic", "life", "scientist"],
        "story": (
            "The scientist turns a problem into a magic show about life. Mia "
            "watches closely and asks how the trick works."
        ),
        "storyZh": (
            "科学家把一道难题变成一场关于生命的魔术表演。米娅仔细观察，并询问魔术是怎样完成的。"
        ),
    },
]


def replace_between(source: str, start: str, end: str, replacement: str) -> str:
    start_index = source.index(start)
    end_index = source.index(end, start_index)
    return source[:start_index] + replacement + source[end_index:]


def replace_function(source: str, name: str, next_name: str, replacement: str) -> str:
    start = source.index(f"function {name}(")
    end = source.index(f"function {next_name}(", start)
    return source[:start] + replacement + source[end:]


def replace_once(source: str, old: str, new: str) -> str:
    if old not in source:
        raise ValueError(f"Expected template text was not found: {old[:80]}")
    return source.replace(old, new, 1)


def js_data(words, scenes, content=CONTENT):
    words_js = "const WORDS = " + json.dumps(
        words, ensure_ascii=False, indent=2
    ) + ";\n\n"
    scenes_js = "const CONTEXT_SCENES = " + json.dumps(
        scenes, ensure_ascii=False, indent=2
    ) + ";\n\n"

    contexts = {}
    for item in words:
        training, training_zh, acceptance, acceptance_zh = content[item["en"]]
        contexts[item["en"]] = {
            "sceneId": next(
                scene["id"] for scene in scenes if item["en"] in scene["wordEns"]
            ),
            "trainingSentence": training,
            "trainingZh": training_zh,
            "acceptanceSentence": acceptance,
            "acceptanceZh": acceptance_zh,
        }
    contexts_js = "const CONTEXTS = " + json.dumps(
        contexts, ensure_ascii=False, indent=2
    ) + ";\n\n"

    modes = [
        ("context-read-zh", "读句辨义", "读完整语境句，选出目标词的中文意思"),
        ("context-listen-zh", "听句辨义", "听完整语境句，选出目标词的中文意思"),
        ("context-listen-en", "听句选词", "听完整语境句，选出空格处的英文单词"),
        ("context-zh-en", "看句选词", "读中文语境，选出空格处的英文单词"),
    ]
    context_stages = []
    for stage_index, (mode, title, instruction) in enumerate(modes, start=1):
        context_stages.append(
            {
                "id": stage_index,
                "mode": mode,
                "title": title,
                "instruction": instruction,
                "wordIndexes": [
                    index for index in range(len(words)) if index % 4 == stage_index - 1
                ],
            }
        )
    context_stages_js = "const CONTEXT_ACCEPTANCE_STAGES = " + json.dumps(
        context_stages, ensure_ascii=False, indent=2
    ) + ";\n\n"

    stages = [
        ("en-zh", "英译中", "看英文单词并听发音，选出正确的中文意思"),
        ("listen-zh", "听音辨义", "听英语发音，选出正确的中文意思"),
        ("listen-en", "听音选词", "听英语发音，选出正确的英文单词"),
        ("zh-en", "中译英", "看中文意思，选出正确的英文单词"),
    ]
    training_stages = []
    for stage_index, (mode, title, instruction) in enumerate(stages, start=1):
        training_stages.append(
            {
                "id": stage_index,
                "mode": mode,
                "title": title,
                "instruction": instruction,
                "wordIndexes": [
                    index for index in range(len(words)) if index % 4 == stage_index - 1
                ],
            }
        )
    stages_js = "const STAGES = " + json.dumps(
        training_stages, ensure_ascii=False, indent=2
    ) + ";\n\n"

    return words_js, scenes_js, contexts_js, context_stages_js, stages_js


def update_ui(source: str, variant: dict, count: int) -> str:
    unit = variant.get("unit", 1)
    unit_number = variant.get("unit_number", f"{unit:02d}")
    unit_label = variant.get("unit_label", f"Unit {unit}")
    unit_tag = variant.get("unit_tag", f"UNIT {unit_number}")
    progress_prefix = variant.get("progress_prefix", f"unit-{unit}")
    source = source.replace("UNIT 01", unit_tag)
    source = source.replace("Unit 1", unit_label)
    source = replace_once(
        source,
        f"单词星球 2.1 · {unit_label}</title>",
        f"单词星球 2.1 · {unit_label} · {variant['label']}</title>",
    )
    source = replace_once(
        source,
        f"单词星球 {unit_label}：20 个单词 × 4 种模式全覆盖训练，再完成 20 题最终验收与错词订正，生成可截图的完整覆盖成绩单。",
        f"单词星球 {unit_label}：{count} 个词条 × 4 种模式全覆盖训练，再完成 {count} 题最终验收与错词订正。",
    )
    source = replace_once(
        source,
        f'<p class="eyebrow">{unit_tag} · 基础词汇</p>',
        f'<p class="eyebrow">{unit_tag} · {variant["eyebrow"]}</p>',
    )
    source = replace_once(
        source,
        "先完成 80 格形、音、义基础训练，再进入四幕校园故事，在真实语境中掌握\n                20 个单词，最后用没看过的新语境完成验收。",
        f"先完成 {count * 4} 格形、音、义基础训练，再进入四幕校园故事，在真实语境中掌握\n                {count} 个词条，最后用没看过的新语境完成验收。",
    )
    source = replace_once(
        source,
        '<span class="fact"><b>20</b> 个单词</span>',
        f'<span class="fact"><b>{count}</b> 个单词</span>',
    )
    source = replace_once(
        source,
        '<span class="fact"><b>80</b> 格基础训练</span>',
        f'<span class="fact"><b>{count * 4}</b> 格基础训练</span>',
    )
    source = replace_once(
        source,
        '<span class="fact"><b>20</b> 题语境训练</span>',
        f'<span class="fact"><b>{count}</b> 题语境训练</span>',
    )
    source = replace_once(source, "<span>20 words</span>", f"<span>{count} words</span>")
    source = replace_once(source, "第一颗学习星球", variant["planet_label"])
    source = replace_once(
        source,
        f"<h2>{unit_label} · 基础词汇</h2>",
        f"<h2>{unit_label} · {variant['eyebrow']}</h2>",
    )
    source = replace_once(
        source,
        "水果、饮品、动物、颜色和校园词汇。题目与选项每次重新排列，\n                  每个单词必须在四种模式中分别答对，错词会循环到本关末尾。",
        variant["description"],
    )
    source = replace_once(
        source,
        '<small id="unit-status-detail">0 / 80 基础训练格</small>',
        f'<small id="unit-status-detail">0 / {count * 4} 基础训练格</small>',
    )
    source = source.replace("听音辨义：20 个单词", f"听音辨义：{count} 个词条")
    source = source.replace("听音选词：20 个单词", f"听音选词：{count} 个词条")
    source = source.replace("中译英：20 个单词", f"中译英：{count} 个词条")
    source = source.replace("四幕故事 + 20 题语境训练", f"四幕故事 + {count} 题语境训练")
    source = replace_once(
        source,
        "<span>80 格基础训练 → 4 幕故事 → 20 题语境训练 → 20 题新语境验收。</span>",
        f"<span>{count * 4} 格基础训练 → 4 幕故事 → {count} 题语境训练 → {count} 题新语境验收。</span>",
    )
    source = source.replace("1 / 20</div>", f"1 / {count}</div>")
    source = source.replace('aria-valuemax="20"', f'aria-valuemax="{count}"')
    source = source.replace("<strong id=\"milestone-count\">20 / 80</strong>", f"<strong id=\"milestone-count\">0 / {count * 4}</strong>")
    source = source.replace("<strong id=\"result-score\">20 / 20</strong>", f"<strong id=\"result-score\">{count} / {count}</strong>")
    source = source.replace("<strong id=\"result-word-coverage\">20 / 20</strong>", f"<strong id=\"result-word-coverage\">{count} / {count}</strong>")
    source = source.replace("<strong id=\"result-mode-coverage\">80 / 80</strong>", f"<strong id=\"result-mode-coverage\">{count * 4} / {count * 4}</strong>")
    source = source.replace("<strong id=\"result-context-coverage\">20 / 20</strong>", f"<strong id=\"result-context-coverage\">{count} / {count}</strong>")
    source = source.replace("当前 80 格训练进度", f"当前 {count * 4} 格训练进度")
    source = replace_once(
        source,
        "const PROGRESS_KEY = 'word-planet-unit-1-progress-v3';",
        f"const PROGRESS_KEY = 'word-planet-{progress_prefix}-{variant['slug']}-progress-v3';",
    )
    source = replace_once(
        source,
        "const LEGACY_PROGRESS_KEY = 'word-planet-unit-1-progress-v2';",
        f"const LEGACY_PROGRESS_KEY = 'word-planet-{progress_prefix}-{variant['slug']}-progress-v2';",
    )
    return source


def update_behavior(source: str) -> str:
    options_function = """function buildQuestion(word, mode, random) {
  const otherWords = WORDS.filter((candidate) => candidate.en !== word.en);
  const related = otherWords.filter((candidate) => candidate.group === word.group);
  const unrelated = otherWords.filter((candidate) => candidate.group !== word.group);
  const valueFor = (candidate) =>
    usesEnglishChoices(mode) ? candidate.en : candidate.zh;
  const correctValue = valueFor(word);
  const distractors = [];
  for (const candidate of [...shuffle(related, random), ...shuffle(unrelated, random)]) {
    if (
      valueFor(candidate) === correctValue ||
      distractors.some((item) => valueFor(item) === valueFor(candidate))
    ) {
      continue;
    }
    distractors.push(candidate);
    if (distractors.length === 3) break;
  }
  const choiceWords = shuffle([word, ...distractors], random);
  const choices = choiceWords.map((choiceWord) => ({
    word: choiceWord,
    value: valueFor(choiceWord),
  }));

  return {
    mode,
    word,
    choices,
    correctValue,
  };
}

"""
    source = replace_function(
        source, "buildQuestion", "buildContextChoices", options_function
    )

    context_choices_function = """function buildContextChoices(word, language, random) {
  const otherWords = WORDS.filter((candidate) => candidate.en !== word.en);
  const related = otherWords.filter((candidate) => candidate.group === word.group);
  const unrelated = otherWords.filter((candidate) => candidate.group !== word.group);
  const valueFor = (candidate) =>
    language === 'zh' ? candidate.zh : candidate.en;
  const usedValues = new Set([valueFor(word)]);
  const distractors = [];
  for (const candidate of [...shuffle(related, random), ...shuffle(unrelated, random)]) {
    const value = valueFor(candidate);
    if (usedValues.has(value)) continue;
    usedValues.add(value);
    distractors.push(candidate);
    if (distractors.length === 3) break;
  }
  const choiceWords = shuffle([word, ...distractors], random);

  return choiceWords.map((choiceWord) => ({
    word: choiceWord,
    value: valueFor(choiceWord),
  }));
}

"""
    source = replace_function(
        source,
        "buildContextChoices",
        "fillContextSentence",
        context_choices_function,
    )

    speech_function = """function naturalSpeechText(text) {
    const replacements = {
      "would('d) like to": "would like to",
      "at the back (of)": "at the back of",
      "How about ...?": "How about",
      "You're welcome.": "You're welcome",
      "a lot of / lots of": "a lot of, or lots of",
      "re": "re",
    };
    let normalized = String(text || '');

    for (const [sourceText, spokenText] of Object.entries(replacements)) {
      normalized = normalized.replaceAll(sourceText, spokenText);
    }

    return normalized.replaceAll(/\\s+/g, ' ').trim();
  }

  function speakText(text) {
    if (!speech) {
      feedback.textContent = '当前浏览器不支持朗读，请尝试使用 Edge、Chrome 或 Safari。';
      return;
    }

    if (voices.length === 0) {
      refreshVoices();
    }

    speech.cancel();
    const utterance = new SpeechSynthesisUtterance(naturalSpeechText(text));
    const preferredVoice =
      voices.find((voice) => /^en-GB/i.test(voice.lang)) ||
      voices.find((voice) => /^en-US/i.test(voice.lang)) ||
      voices.find((voice) => /^en([-_]|$)/i.test(voice.lang));
    utterance.lang = preferredVoice?.lang || 'en-GB';
    utterance.rate = 0.78;
    utterance.pitch = 1;
    utterance.volume = 1;

    if (preferredVoice) {
      utterance.voice = preferredVoice;
    }

    const speakerButton = document.querySelector('[data-action="replay"]');
    speakerButton?.classList.add('is-speaking');
    utterance.onend = () => speakerButton?.classList.remove('is-speaking');
    utterance.onerror = (event) => {
      speakerButton?.classList.remove('is-speaking');

      if (event.error !== 'canceled') {
        feedback.textContent = '英语语音播放失败，请再点击一次喇叭重试。';
      }
    };
    speech.speak(utterance);
  }

  """
    source = replace_function(source, "speakText", "playEffect", speech_function)

    progress_function = """function updateProgress() {
    if (state.phase === 'training') {
      const audit = Core.auditTrainingCoverage(progress.training.mastery);
      const roundWordCount = Core.WORDS.length;
      const masteredThisRound = roundWordCount - progress.training.queue.length;
      progressFill.style.width = `${(audit.mastered / audit.total) * 100}%`;
      progressTrack.setAttribute('aria-valuemax', String(audit.total));
      progressTrack.setAttribute('aria-valuenow', String(audit.mastered));
      questionCount.textContent = `${masteredThisRound} / ${roundWordCount} 已掌握`;
      return;
    }

    if (state.phase === 'context') {
      const audit = Core.auditContextCoverage(progress.contextTraining.mastery);
      const sceneWordCount = currentContextScene()?.wordEns.length || 0;
      const masteredThisScene = sceneWordCount - progress.contextTraining.queue.length;
      progressFill.style.width = `${(audit.mastered / audit.total) * 100}%`;
      progressTrack.setAttribute('aria-valuemax', String(audit.total));
      progressTrack.setAttribute('aria-valuenow', String(audit.mastered));
      questionCount.textContent = `${masteredThisScene} / ${sceneWordCount} 本幕已掌握`;
      return;
    }

    if (state.phase === 'review') {
      const progressPercent =
        state.reviewTotal === 0 ? 0 : (state.reviewCorrected / state.reviewTotal) * 100;
      progressFill.style.width = `${progressPercent}%`;
      progressTrack.setAttribute('aria-valuemax', String(state.reviewTotal));
      progressTrack.setAttribute('aria-valuenow', String(state.reviewCorrected));
      questionCount.textContent =
        `${state.reviewCorrected} / ${state.reviewTotal} 已订正`;
      return;
    }

    const total = state.questions.length || Core.WORDS.length;
    const completed = state.answeredCount;
    const displayQuestion = Math.min(completed + 1, total);
    progressFill.style.width = `${(completed / total) * 100}%`;
    progressTrack.setAttribute('aria-valuemax', String(total));
    progressTrack.setAttribute('aria-valuenow', String(completed));
    questionCount.textContent = `${displayQuestion} / ${total}`;
  }

  """
    source = replace_function(
        source, "updateProgress", "replayControlMarkup", progress_function
    )

    replacements = {
        "`最终验收 · 随机第 ${state.questionIndex + 1}/20 · ${stage.title}`":
            "`最终验收 · 随机第 ${state.questionIndex + 1}/${state.questions.length} · ${stage.title}`",
        "? '20 个单词 × 4 种模式已经全部掌握。接下来进入四幕校园故事，在完整语境中继续学习这 20 个单词。'":
            "? `${Core.WORDS.length} 个词条 × 4 种模式已经全部掌握。接下来进入四幕校园故事，在完整语境中继续学习这 ${Core.WORDS.length} 个词条。`",
        "? '四幕故事和 20 个语境题已经全部完成。最终验收会使用全新的句子，检查孩子能否把单词迁移到陌生语境。'":
            "? `四幕故事和 ${Core.WORDS.length} 个语境题已经全部完成。最终验收会使用全新的句子，检查孩子能否把词条迁移到陌生语境。`",
        ": '本幕的 5 个单词都已在句子中答对。下一幕会继续使用新的生活场景，并复习前面学过的词。';":
            ": `本幕的 ${currentContextScene()?.wordEns.length || 0} 个词条都已在句子中答对。下一幕会继续使用新的生活场景，并复习前面学过的词。`;",
        "'80 / 80 模式、20 / 20 语境和 20 / 20 单词覆盖均已完成，验收错词也已全部订正。'":
            "`${Core.WORDS.length * 4} / ${Core.WORDS.length * 4} 模式、${Core.WORDS.length} / ${Core.WORDS.length} 语境和 ${Core.WORDS.length} / ${Core.WORDS.length} 词条覆盖均已完成，验收错词也已全部订正。`",
        "`${audit.mastered} / 80 模式已掌握`":
            "`${audit.mastered} / ${audit.total} 模式已掌握`",
        "`${contextAudit.mastered} / 20 语境已掌握`":
            "`${contextAudit.mastered} / ${contextAudit.total} 语境已掌握`",
        "`验收 ${progress.bestPassed.accuracy}% · 语境 ${contextAudit.mastered}/20`":
            "`验收 ${progress.bestPassed.accuracy}% · 语境 ${contextAudit.mastered}/${contextAudit.total}`",
        "? '20 / 20 · 等待新语境验收'":
            "? `${contextAudit.total} / ${contextAudit.total} · 等待新语境验收`",
        ": '80 / 80 · 下一步进入语境训练';":
            ": `${audit.total} / ${audit.total} · 下一步进入语境训练`;",
        "unitStatusDetail.textContent = '0 / 80 训练格';":
            "unitStatusDetail.textContent = `0 / ${audit.total} 训练格`;",
    }
    for old, new in replacements.items():
        source = replace_once(source, old, new)

    navigation_css = """
      .topbar-actions {
        display: flex;
        align-items: center;
        gap: 9px;
      }

      .home-link {
        display: inline-flex;
        min-height: 30px;
        align-items: center;
        padding: 0 12px;
        border: 1px solid var(--line);
        border-radius: 999px;
        color: #c7d7ff;
        background: rgba(12, 26, 61, 0.6);
        font-size: 10px;
        font-weight: 800;
        text-decoration: none;
        transition:
          border-color 0.16s ease,
          color 0.16s ease;
      }

      .home-link:hover {
        border-color: rgba(97, 217, 255, 0.42);
        color: #effaff;
      }

      @media (max-width: 560px) {
        .topbar .unit-tag {
          display: none;
        }

        .home-link {
          padding: 0 10px;
          font-size: 9px;
        }
      }
    """
    source = source.replace(
        "\n    </style>",
        "\n" + navigation_css.strip() + "\n    </style>",
        1,
    )

    tag_start = source.index('        <span class="unit-tag">')
    tag_end = source.index("</span>", tag_start) + len("</span>")
    unit_tag = source[tag_start:tag_end]
    topbar_actions = (
        '        <div class="topbar-actions">\n'
        '          <a class="home-link" href="../../" aria-label="返回全部单元">← 返回单元列表</a>\n'
        f"          {unit_tag.strip()}\n"
        "        </div>"
    )
    source = source[:tag_start] + topbar_actions + source[tag_end:]
    return source


def validate(words, scenes, content=CONTENT):
    expected = {item["en"] for item in words}
    scene_words = [word_en for scene in scenes for word_en in scene["wordEns"]]
    if set(scene_words) != expected or len(scene_words) != len(expected):
        raise ValueError("Every generated word must appear in exactly one scene")
    if set(content) < expected:
        raise ValueError("Every generated word must have context content")
    if len({item["en"] for item in words}) != len(words):
        raise ValueError("Generated words must be unique")

    for item in words:
        item_content = content[item["en"]]
        for sentence in (item_content[0], item_content[2], item_content[3]):
            if sentence.count("{{word}}") != 1:
                raise ValueError(
                    f"Context text for {item['en']} must contain one placeholder"
                )


def build(variant):
    words = variant["words"]
    scenes = variant["scenes"]
    content = variant["content"]
    validate(words, scenes, content)

    source = SOURCE.read_text(encoding="utf-8")
    words_js, scenes_js, contexts_js, context_stages_js, stages_js = js_data(
        words, scenes, content
    )
    source = replace_between(
        source, "const WORDS =", "const CONTEXT_SCENES =", words_js
    )
    source = replace_between(
        source, "const CONTEXT_SCENES =", "const CONTEXTS =", scenes_js
    )
    source = replace_between(
        source, "const CONTEXTS =", "const CONTEXT_ACCEPTANCE_STAGES =", contexts_js
    )
    source = replace_between(
        source,
        "const CONTEXT_ACCEPTANCE_STAGES =",
        "const STAGES =",
        context_stages_js,
    )
    source = replace_between(source, "const STAGES =", "function shuffle(", stages_js)
    source = update_ui(source, variant, len(words))
    source = update_behavior(source)

    output_dir = ROOT / "outputs" / variant["slug"]
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "index.html"
    output_file.write_text(source, encoding="utf-8")
    print(f"{variant['label']}: {output_file} ({len(words)} words)")


VARIANTS = [
    {
        "slug": "v2.1-unit4",
        "unit": 4,
        "label": "全部 35 条",
        "eyebrow": "全册词汇",
        "planet_label": "第四颗学习星球",
        "description": (
            "学科、学习、能力、时间、音乐、科学人物和地点等 Unit 4 全册词汇。"
            "题目与选项每次重新排列，每个词条必须在四种模式中分别答对，"
            "短语和专有名词也完整覆盖。"
        ),
        "words": FULL_WORDS,
        "scenes": FULL_SCENES,
        "content": CONTENT,
    },
    {
        "slug": "v2.1-unit4-key",
        "unit": 4,
        "label": "重点 22 条",
        "eyebrow": "重点词汇",
        "planet_label": "第四颗学习星球",
        "description": (
            "按教材星标筛选的 Unit 4 重点词汇，共 22 条。题目与选项每次重新排列，"
            "每个词条必须在四种模式中分别答对，再进入精简四幕语境和最终验收。"
        ),
        "words": KEY_WORDS,
        "scenes": KEY_SCENES,
        "content": CONTENT,
    },
]


if __name__ == "__main__":
    for item in VARIANTS:
        build(item)
