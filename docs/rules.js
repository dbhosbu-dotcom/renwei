// 自动生成，请勿手改 —— 由 cli/build_web_rules.py 从 metrics.json + profiles/ 生成
window.RENWEI_RULES = {
 "basis_chars": 130000,
 "absolute": [
  "anthropomorphism"
 ],
 "profiles": {
  "default": {
   "label": "非虚构（科普/商业/通用）",
   "metrics": [
    {
     "id": "em_dash_overuse",
     "name": "破折号滥用",
     "detect": {
      "type": "literal",
      "pattern": "——"
     },
     "normal_max": 120,
     "warn_at": 200,
     "fail_at": 400,
     "fix": "句中「——X——」→「，X，」；句末「——X」→「。X」；仅真正强调/反义时保留，每章≤3处",
     "rule": 44
    },
    {
     "id": "strawman_negation_density",
     "name": "不是X而是Y密度",
     "detect": {
      "type": "regex",
      "re": "不是[^，。]{1,20}[，,]?而是"
     },
     "normal_max": 30,
     "warn_at": 50,
     "fail_at": 80,
     "fix": ">50 时将其中≥30%改为直接陈述；优先清理连续两段都出现的",
     "rule": 45
    },
    {
     "id": "transition_cadence_repetition",
     "name": "下一章我们…过渡雷同",
     "detect": {
      "type": "regex",
      "re": "下一(章|周|节|部分)[^。]{0,6}我们"
     },
     "normal_max": 3,
     "warn_at": null,
     "fail_at": 8,
     "fix": "改用自然过渡/设问过渡/结尾留钩子",
     "rule": 47
    },
    {
     "id": "colon_density",
     "name": "冒号密度/标题:解释模式",
     "detect": {
      "type": "literal",
      "pattern": "："
     },
     "normal_max": 800,
     "warn_at": 1000,
     "fail_at": 1500,
     "fix": "「X：Y」→「X是Y」或「X。Y」；保留副标题/引语引导",
     "rule": 49
    },
    {
     "id": "rule_of_three_overuse",
     "name": "三项排比滥用",
     "detect": {
      "type": "regex",
      "re": "[^，。、]+、[^，。、]+、[^，。、]+[，。]"
     },
     "normal_max": 350,
     "warn_at": 500,
     "fail_at": 700,
     "fix": "同段≥2组三项排比→砍1组；让三项排比成为亮点而非常态",
     "rule": 50
    },
    {
     "id": "de_zi_chain",
     "name": "欧化「的」字长定语链",
     "detect": {
      "type": "sentence",
      "re": "的[^，。；]*的[^，。；]*的"
     },
     "normal_max": null,
     "warn_at": null,
     "fail_at": null,
     "fix": "长定语拆短句；动作→结果流水句代替「关于…的…」",
     "rule": 21
    },
    {
     "id": "anthropomorphism",
     "name": "过度拟人化",
     "detect": {
      "type": "regex",
      "re": "试图|想要|察觉|担心|意识到|全力以赴|伺机|游荡|决心|扮演.{0,4}角色|发挥.{0,4}作用"
     },
     "normal_max": 2,
     "warn_at": null,
     "fail_at": null,
     "fix": "「X试图/想要/担心/决定」→「X导致/引起/触发/抑制/加速」；全书拟人化≤2处",
     "rule": 38
    }
   ],
   "manual": [
    "30秒读懂框模板僵化",
    "人味密度",
    "句式长短节奏",
    "结构权重配比",
    "比喻意象域一致性",
    "白描与渲染配比"
   ]
  },
  "fiction": {
   "label": "小说 / 剧本",
   "metrics": [
    {
     "id": "em_dash_overuse",
     "name": "破折号滥用",
     "detect": {
      "type": "literal",
      "pattern": "——"
     },
     "normal_max": 390,
     "warn_at": 600,
     "fail_at": 900,
     "fix": "句中「——X——」→「，X，」；句末「——X」→「。X」；仅真正强调/反义时保留，每章≤3处",
     "rule": 44
    },
    {
     "id": "strawman_negation_density",
     "name": "不是X而是Y密度",
     "detect": {
      "type": "regex",
      "re": "不是[^，。]{1,20}[，,]?而是"
     },
     "normal_max": 30,
     "warn_at": 50,
     "fail_at": 80,
     "fix": ">50 时将其中≥30%改为直接陈述；优先清理连续两段都出现的",
     "rule": 45
    },
    {
     "id": "transition_cadence_repetition",
     "name": "下一章我们…过渡雷同",
     "detect": {
      "type": "regex",
      "re": "下一(章|周|节|部分)[^。]{0,6}我们"
     },
     "normal_max": 3,
     "warn_at": null,
     "fail_at": 8,
     "fix": "改用自然过渡/设问过渡/结尾留钩子",
     "rule": 47
    },
    {
     "id": "colon_density",
     "name": "冒号密度/标题:解释模式",
     "detect": {
      "type": "literal",
      "pattern": "："
     },
     "normal_max": 600,
     "warn_at": 900,
     "fail_at": 1300,
     "fix": "「X：Y」→「X是Y」或「X。Y」；保留副标题/引语引导",
     "rule": 49
    },
    {
     "id": "rule_of_three_overuse",
     "name": "三项排比滥用",
     "detect": {
      "type": "regex",
      "re": "[^，。、]+、[^，。、]+、[^，。、]+[，。]"
     },
     "normal_max": 700,
     "warn_at": 1000,
     "fail_at": 1400,
     "fix": "同段≥2组三项排比→砍1组；让三项排比成为亮点而非常态",
     "rule": 50
    },
    {
     "id": "de_zi_chain",
     "name": "欧化「的」字长定语链",
     "detect": {
      "type": "sentence",
      "re": "的[^，。；]*的[^，。；]*的"
     },
     "normal_max": null,
     "warn_at": null,
     "fail_at": null,
     "fix": "长定语拆短句；动作→结果流水句代替「关于…的…」",
     "rule": 21
    },
    {
     "id": "cliche_somatic",
     "name": "陈腐身体反应",
     "detect": {
      "type": "regex",
      "re": "心里一紧|心中一紧|心如刀绞|瞳孔一缩|不禁打了个寒颤|打了个寒颤|呼吸一滞|后背发凉|攥紧了?拳头|咬紧牙关|心头一震|眉头紧锁"
     },
     "normal_max": 20,
     "warn_at": 40,
     "fail_at": 70,
     "fix": "同一种反应全书≤2次；换成具体而非典型的反应——不是「手在抖」，是「钥匙插了三次才进锁孔」",
     "rule": "F4"
    },
    {
     "id": "telling_not_showing",
     "name": "情绪直述（告知而非呈现）",
     "detect": {
      "type": "regex",
      "re": "(感到|觉得|心中充满|内心充满|心里充满)[^。！？]{0,8}(悲伤|痛苦|愤怒|喜悦|快乐|失落|绝望|恐惧|焦虑|欣慰|激动)"
     },
     "normal_max": 25,
     "warn_at": 50,
     "fail_at": 90,
     "fix": "改成动作、身体细节或环境；快节奏段落可保留直述，不必每处展开",
     "rule": "F2"
    },
    {
     "id": "generic_scene_opener",
     "name": "万能场景开头",
     "detect": {
      "type": "regex",
      "re": "阳光透过[^。]{0,10}(洒|照)|微风轻轻(拂过|吹过)|空气中弥漫着|天空湛蓝|街道上人来人往|阳光明媚"
     },
     "normal_max": 3,
     "warn_at": 8,
     "fail_at": 15,
     "fix": "开场第一句必须只属于这个场景。检验：搬到另一本书的另一章还成立吗？成立就是废句",
     "rule": "F3"
    },
    {
     "id": "adverb_heavy_action",
     "name": "形容词过载的动作描写",
     "detect": {
      "type": "regex",
      "re": "(猛地|狠狠|快速地|用力地|急忙|连忙|迅速地)[^。！？]{0,12}(猛地|狠狠|快速地|用力地|急忙|连忙|迅速地)"
     },
     "normal_max": 10,
     "warn_at": 25,
     "fail_at": 50,
     "fix": "动作句里副词最多留一个；优先换更准确的动词（推→撞/顶/掀），而不是给弱动词加副词",
     "rule": "F10"
    },
    {
     "id": "dialogue_tag_monotony",
     "name": "对话标签单调（说/道 一把梭）",
     "detect": {
      "type": "regex",
      "re": "(说道|说|道)\\s*[：:]\\s*[「『“\"]|[」』”\"]\\s*[^。！？\\n]{0,6}(说道|说|道)\\s*[。，,！？]"
     },
     "normal_max": 200,
     "warn_at": 400,
     "fail_at": 700,
     "fix": "对话标签不必每句都有；用动作替代标签（他把烟摁灭）。遮住人名读一遍——认不出谁在说话就是失败",
     "rule": "F1"
    }
   ],
   "manual": [
    "30秒读懂框模板僵化",
    "人味密度",
    "句式长短节奏",
    "结构权重配比",
    "比喻意象域一致性",
    "白描与渲染配比",
    "设定漂移",
    "伏笔未回收",
    "节拍平均",
    "角色 OOC 与动机断裂",
    "视角泄漏"
   ]
  }
 },
 "phrases": {
  "AI 腔调": {
   "rules": "2,10,15,17,18",
   "list": [
    "值得注意的是",
    "需要强调的是",
    "不可否认",
    "毋庸置疑",
    "众所周知",
    "总而言之",
    "综上所述",
    "与此同时",
    "在此背景下",
    "首先",
    "其次",
    "此外",
    "再者",
    "不等于",
    "不意味着",
    "不构成",
    "仅为参考",
    "请咨询",
    "遵医嘱",
    "专业人士的指导",
    "未来可期",
    "让我们一起",
    "踏上一段",
    "改变人生的旅程",
    "保驾护航",
    "双刃剑"
   ]
  },
  "空洞修饰": {
   "rules": "12,14",
   "list": [
    "极其重要",
    "不可或缺",
    "至关重要",
    "显著的成效",
    "全方位",
    "提质增效",
    "深入探讨",
    "赋能",
    "抓手",
    "打法",
    "闭环",
    "颗粒度",
    "底层逻辑",
    "顶层设计",
    "在当今",
    "背景下",
    "随着.{0,8}的发展"
   ]
  },
  "欧化中文": {
   "rules": "22,23,24,26",
   "list": [
    "进行了",
    "作出了",
    "做出了",
    "加以",
    "予以",
    "被.{0,6}所",
    "通过.{0,20}使",
    "通过.{0,20}让",
    "经过.{0,15}使",
    "当.{0,12}的时候",
    "在.{0,6}方面",
    "发挥着.{0,8}作用"
   ]
  },
  "模糊归因": {
   "rules": "16,39",
   "list": [
    "研究表明",
    "专家认为",
    "业内人士指出",
    "越来越多的证据",
    "学界普遍",
    "有研究显示",
    "大量数据表明",
    "某知名",
    "某国际知名",
    "某大厂"
   ]
  },
  "过度拟人": {
   "rules": "38",
   "list": [
    "试图",
    "伺机",
    "游荡",
    "全力以赴",
    "察觉到",
    "意识到",
    "扮演.{0,6}角色",
    "决心"
   ],
   "fiction_off": true
  },
  "虚构·陈腐反应": {
   "rules": "F4",
   "list": [
    "心里一紧",
    "心中一紧",
    "心如刀绞",
    "瞳孔一缩",
    "打了个寒颤",
    "呼吸一滞",
    "后背发凉",
    "咬紧牙关",
    "眉头紧锁"
   ],
   "fiction_only": true
  },
  "虚构·万能场景": {
   "rules": "F3",
   "list": [
    "阳光透过.{0,8}洒",
    "微风轻轻",
    "空气中弥漫着",
    "天空湛蓝",
    "阳光明媚"
   ],
   "fiction_only": true
  },
  "虚构·情绪直述": {
   "rules": "F2",
   "list": [
    "感到.{0,6}(悲伤|痛苦|愤怒|喜悦|失落|绝望|恐惧)",
    "内心充满",
    "心中充满"
   ],
   "fiction_only": true
  }
 },
 "version": "2.2.0"
};
