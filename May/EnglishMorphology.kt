package com.yaman.keyboard.ime

/**
 * دوال اللغة الإنجليزية الصرفية: كل صيغة كلمة واحدة ملتصقة، لا صيغ من
 * كلمتين منفصلتين. الكلمات مصنفة فرزاً صحيحاً، وكل كلمة في دوالها
 * المناسبة التي تقبلها وتُستخدم فيها فعلاً فقط: الأفعال المنتظمة وحدها
 * لماضي ed، والأسماء المعدودة وحدها للجمع والملكية، والصفات القصيرة
 * القابلة للتفضيل وحدها لـ er/est، وأدوات التعريف والتنكير كلمات عادية
 * لا دوال لها.
 * الألف الأول وأهم ألف ثانٍ وثالث: 3000 كلمة مصنفة، والحد الأقصى عشرة آلاف.
 * قاعدة اللواحق: الأصل وحده في القائمة، والمشتق بأي لاحقة تولّده الدالة
 * ولا يوضع أصلاً مستقلاً: depress تولّد depressed، وdisgust تولّد
 * disgusting، وwonder تولّد wonderful بدالة ful.
 * قاعدة الاسم والفعل: الكلمة التي تصلح اسماً وفعلاً بنفس اللفظ توضع
 * فعلاً لا اسماً إن كان فعلها مستعملاً فعلاً في الكلام اليومي، فالأصل
 * الاسم والفعل في نفس الوقت والتصريف منه: water ماء وتولّد waters
 * عندما تكون فعلاً، وfriend صديق وتولّد friended بمعنى أضاف صديقاً
 * في التواصل. أما ما فعله هامشي أو قاموسي فقط فيبقى اسماً.
 * ============================================================
 * ENGLISH MORPHOLOGY — قواعد العمل لمن يعمل على هذا الملف
 * ============================================================
 * 1) الحد الأقصى عشرة آلاف كلمة مصنفة، والهدف العملي خمسة آلاف جذر؛
 *    تُضاف الكلمات بأهميتها وشيوعها، الأهم أولاً.
 * 2) الأصل وحده في القائمة، والمشتق بأي لاحقة تولّده الدالة ولا يوضع
 *    أصلاً مستقلاً: depress تولّد depressed، وdisgust تولّد disgusting،
 *    وwonder تولّد wonderful.
 * 3) المنتهية بـ e في الماضي المنتظم تأخذ d فقط: love تصير loved
 *    (أي نحذف e ونضيف ed).
 * 4) الكلمة التي تصلح اسماً وفعلاً بنفس اللفظ توضع فعلاً إن كان فعلها
 *    شائعاً مستعملاً فعلاً، فالأصل الاسم والفعل معاً والتصريف منه:
 *    water تولّد waters. وما فعله هامشي أو قاموسي فقط يبقى اسماً:
 *    mother وspoon وsun.
 * 5) المستعمل فعلاً فقط: كل كلمة في دوالها التي تقبلها وتُستخدم فيها
 *    في الكلام الحقيقي، لا مجرد صيغة صحيحة في القاموس. تُفحص كل كلمة
 *    على حدة قبل إضافتها، وتُحذف من أي دالة لا تصح لها.
 * 6) الأفعال غير المنتظمة بلا ed: go وhave وbe وcome وstand وdrink.
 * 7) الصفات الطويلة بلا er/est، فهي تأخذ more/most وهي كلمتان منفصلتان
 *    لا تدخلان هنا؛ er/est للقصيرة القابلة للتفضيل فقط.
 * 8) الأسماء غير المعدودة وغير منتظمة الجمع بلا دالة جمع.
 * 9) كل صيغة ملتصقة كلمة واحدة؛ لا سوابق أو لواحق منفصلة ككلمة وحدها،
 *    وأدوات التعريف والتنكير كلمات عادية لا دوال لها.
 * 10) الاقتراحات: سبع صيغ كحد أقصى، ولا تُقترح صيغة كتب المستخدم أقل
 *     من 30% منها، والكلمات التي استعملها المستخدم تأتي أولاً.
 * 11) أسماء الدوال إنجليزية معبّرة تُفهم من الاسم، ولكل قسم ودالة عنوان
 *     إنجليزي ووصف عربي في ملاحظة داخل الكود.
 */
internal object EnglishMorphology {

    // ------------------------------------------------------------
    // SECTION 1: VERBS
    // قسم الأفعال: أصول الأفعال، وتشمل ما يصلح اسماً وفعلاً بنفس اللفظ وفعله مستعمل فعلاً.
    // ------------------------------------------------------------
    // ===== قسم الأفعال =====
    // أفعال تقبل s الغائب وing. غير المنتظمة منها لا تأخذ ed.
    private val verbs = listOf(
        "write", "run", "walk", "study", "play", "watch", "wash", "fix",
        "become", "bring", "grow", "let", "begin", "cut", "get", "come",
        "be", "have", "go", "do", "make", "take", "see", "know",
        "think", "work", "live", "love", "help", "start", "stop", "plan",
        "sit", "put", "swim", "travel", "die", "lie", "tie", "dance",
        "drive", "teach", "read", "learn", "speak", "listen", "talk", "call",
        "ask", "answer", "open", "close", "wait", "need", "want", "like",
        "look", "use", "try", "carry", "cry", "enjoy", "stay", "visit",
        "finish", "change", "move", "show", "hear", "feel", "keep", "mean",
        "set", "meet", "pay", "say", "sell", "send", "build", "lose",
        "win", "catch", "buy", "give", "find", "tell", "leave", "happen",
        "provide", "continue", "lead", "understand", "follow", "create", "allow", "add",
        "spend", "offer", "remember", "consider", "appear", "serve", "expect", "fall",
        "reach", "kill", "remain", "suggest", "raise", "pass", "require", "report",
        "decide", "pull", "return", "explain", "hope", "develop", "break", "receive",
        "agree", "support", "hit", "produce", "eat", "cover", "draw", "choose",
        "cause", "point", "realize", "place", "involve", "seek", "throw", "forget",
        "smile", "prepare", "join", "suffer", "announce", "thank", "introduce", "marry",
        "push", "save", "perform", "worry", "pick", "wear", "argue", "check",
        "arrive", "laugh", "notice", "imagine", "replace", "fight", "describe", "wonder",
        "search", "accept", "enter", "share", "reduce", "sing", "deliver", "collect",
        "affect", "recognize", "tend", "exist", "protect", "damage", "control", "cross",
        "mention", "attack", "claim", "remove", "confirm", "depend", "compare", "fail",
        "avoid", "manage", "encourage", "admit", "hide", "belong", "repair", "improve",
        "release", "refuse", "handle", "invite", "repeat", "examine", "shake", "survive",
        "escape", "pretend", "connect", "warn", "prefer", "discover", "complain", "divide",
        "rely", "apply", "identify", "name", "print", "turn", "design", "elect",
        "form", "gain", "install", "invent", "record", "unite", "view", "believe",
        "count", "desire", "favour", "predict", "prevent", "remark", "respect", "value",
        "measure", "reason", "suit", "touch", "own", "paint", "clean", "cook",
        "farm", "hunt", "publish", "train", "achieve", "act", "adapt", "address",
        "admire", "adopt", "advance", "advise", "afford", "aim", "alarm", "alert",
        "apologize", "appeal", "appoint", "appreciate", "approach", "approve", "arrange", "arrest",
        "assign", "assist", "assume", "attach", "attempt", "attend", "attract", "bake",
        "balance", "ban", "base", "beg", "behave", "blame", "bless", "blind",
        "block", "boil", "borrow", "bother", "bounce", "bow", "branch", "breathe",
        "brush", "bury", "calculate", "calm", "camp", "cancel", "care", "celebrate",
        "challenge", "charge", "chase", "cheat", "chew", "chop", "clap", "clear",
        "climb", "comb", "command", "comment", "commit", "communicate", "compete", "complete",
        "concentrate", "concern", "conclude", "conduct", "consist", "contain", "copy", "correct",
        "crack", "crash", "crush", "cure", "debate", "decay", "decorate", "delay",
        "demand", "deny", "destroy", "detect", "dial", "disappear", "disappoint", "discuss",
        "dismiss", "display", "drag", "drain", "dress", "gather", "wipe", "wrestle",
        "yawn", "zip", "zoom", "drift", "drill", "drip", "drown", "earn",
        "edit", "educate", "embarrass", "employ", "enable", "engage", "enhance", "ensure",
        "entertain", "excite", "expand", "arise", "awake", "bear", "beat", "bend",
        "bind", "bite", "blow", "breed", "broadcast", "cast", "creep", "feed",
        "flee", "fling", "fly", "forgive", "freeze", "hang", "hold", "hurt",
        "kneel", "lay", "lend", "mislead", "mistake", "overcome", "overhear", "oversee",
        "overtake", "overthrow", "ride", "ring", "sew", "shine", "shoot", "shrink",
        "slide", "sow", "spread", "steal", "sting", "strive", "swear", "sweep",
        "swing", "tear", "undertake", "weave", "weep", "wind", "withdraw", "withstand",
        "burst", "behold", "forsake", "abolish", "absorb", "accelerate", "accommodate", "accompany",
        "accomplish", "accumulate", "accuse", "acknowledge", "acquire", "activate", "adjust", "administer",
        "advertise", "advocate", "allocate", "annoy", "anticipate", "applaud", "assemble", "assess",
        "associate", "assure", "audit", "authorize", "automate", "award", "bargain", "benefit",
        "book", "boost", "bridge", "budget", "burn", "capture", "characterize", "cite",
        "classify", "code", "collapse", "combine", "compile", "compose", "comprehend", "compute",
        "confess", "consent", "construct", "consult", "consume", "contact", "contract", "contrast",
        "contribute", "convert", "cooperate", "coordinate", "correspond", "crawl", "criticize", "cultivate",
        "dare", "deceive", "declare", "decrease", "dedicate", "defeat", "defend", "define",
        "delete", "demonstrate", "depart", "deploy", "deposit", "derive", "deserve", "detach",
        "determine", "differ", "differentiate", "diminish", "dispose", "dispute", "distinguish", "distribute",
        "disturb", "dive", "divorce", "document", "dominate", "donate", "download", "dream",
        "eliminate", "emphasize", "encounter", "enforce", "erase", "establish", "estimate", "evaluate",
        "exclude", "execute", "exhaust", "explode", "exploit", "explore", "export", "expose",
        "express", "extend", "extract", "facilitate", "fade", "fetch", "figure", "fill",
        "filter", "finance", "float", "focus", "formulate", "frighten", "fry", "function",
        "fund", "generate", "govern", "graduate", "grant", "grasp", "greet", "guarantee",
        "harvest", "heal", "hesitate", "highlight", "hire", "ignore", "illustrate", "imitate",
        "implement", "imply", "import", "impose", "include", "indicate", "inform", "inherit",
        "initiate", "inject", "injure", "inquire", "insert", "insist", "inspect", "inspire",
        "instruct", "insult", "insure", "integrate", "intend", "interact", "interpret", "interrupt",
        "interview", "invest", "investigate", "issue", "justify", "lack", "launch", "level",
        "locate", "lower", "maintain", "manufacture", "melt", "mimic", "minimize", "mix",
        "modify", "monitor", "multiply", "murder", "negotiate", "notify", "obey", "observe",
        "obtain", "occupy", "offend", "operate", "oppose", "organize", "originate", "owe",
        "panic", "participate", "persuade", "photograph", "picnic", "please", "polish", "pollute",
        "possess", "postpone", "pour", "practice", "preserve", "proceed", "process", "promote",
        "pronounce", "propose", "protest", "punish", "purchase", "pursue", "qualify", "recommend",
        "recover", "recruit", "reflect", "reform", "regulate", "reject", "relate", "relax",
        "remind", "render", "represent", "resemble", "reserve", "resist", "resolve", "respond",
        "restore", "restrict", "retain", "retire", "reveal", "revise", "satisfy", "scare",
        "schedule", "secure", "select", "separate", "settle", "shape", "shift", "signify",
        "simplify", "smell", "solve", "specify", "strengthen", "succeed", "summarize", "suppose",
        "surrender", "surround", "sustain", "symbolize", "threaten", "tighten", "tolerate", "trace",
        "transform", "translate", "treat", "trigger", "unify", "unlock", "upgrade", "upload",
        "urge", "utilize", "vary", "verify", "weigh", "witness", "yield", "permit",
        "occur", "equip", "grab", "chat", "rob", "hug", "nod", "pat",
        "pinch", "plug", "stir", "strap", "trot", "tug", "detail", "disable",
        "discipline", "interest", "isolate", "limit", "mark", "amaze", "bore", "charm",
        "complicate", "confuse", "depress", "disgust", "fascinate", "miss", "overwhelm", "refine",
        "surprise", "tire", "avail", "comfort", "fashion", "adore", "profit", "pray",
        "wander", "wed", "friend", "shop", "store", "question", "right", "head",
        "end", "face", "force", "park", "average", "cloud", "colour", "cost",
        "date", "deal", "doubt", "drop", "exchange", "excuse", "exercise", "fault",
        "fear", "feature", "file", "film", "fire", "firm", "fish", "flash",
        "flavour", "flood", "flow", "fold", "gaze", "glance", "grin", "guard",
        "guess", "guide", "hand", "harm", "hate", "heat", "hurry", "increase",
        "influence", "joke", "judge", "jump", "kick", "kiss", "knock", "label",
        "lift", "light", "link", "load", "lock", "march", "match", "matter",
        "mind", "model", "note", "order", "pack", "pain", "paper", "part",
        "pause", "phone", "plant", "plot", "present", "press", "price", "promise",
        "race", "rain", "regard", "register", "regret", "rent", "reply", "request",
        "rescue", "rest", "review", "reward", "rise", "risk", "rock", "roll",
        "rub", "rule", "rush", "sack", "sail", "scratch", "seat", "sense",
        "shelter", "shock", "shout", "sigh", "sign", "signal", "sin", "sink",
        "ski", "slip", "smoke", "sort", "sound", "spell", "spill", "spot",
        "squeeze", "stare", "step", "stick", "stress", "stretch", "strike", "strip",
        "stroke", "struggle", "supply", "suspect", "swallow", "switch", "tap", "taste",
        "test", "tip", "tour", "trade", "trap", "trick", "trip", "trouble",
        "twist", "type", "update", "voice", "vote", "wake", "wave", "welcome",
        "whisper", "whistle", "wire", "wish", "wrap", "wreck", "yell", "account",
        "age", "amount", "angle", "arm", "author", "state", "group", "program",
        "number", "eye", "side", "house", "service", "line", "team", "kid",
        "back", "parent", "party", "result", "market", "experience", "class", "field",
        "rate", "drug", "message", "baby", "tree", "source", "chance", "table",
        "picture", "size", "season", "holiday", "weekend", "pound", "tax", "bill",
        "battle", "shadow", "doctor", "nurse", "partner", "soldier", "engineer", "minister",
        "master", "flower", "beach", "bank", "station", "wall", "floor", "corner",
        "centre", "edge", "top", "bottom", "ground", "star", "storm", "garden",
        "video", "shoulder", "skin", "lunch", "dish", "chair", "clock", "key",
        "bag", "box", "bottle", "bowl", "fork", "bicycle", "bus", "boat",
        "ship", "taxi", "wheel", "pen", "pencil", "coat", "button", "pocket",
        "skirt", "belt", "project", "subject", "toy", "card", "ticket", "map",
        "distance", "speed", "pride", "will", "humour", "labour", "harbour", "border",
        "mask", "summer", "winter", "page", "email", "stone", "tail", "wing",
        "root", "seed", "curl", "board", "boot", "bubble", "bundle", "cable",
        "captain", "cart", "cave", "chain", "channel", "chart", "circle", "coach",
        "coast", "coin", "condition", "contest", "couple", "craft", "crop", "crowd",
        "curve", "cycle", "dawn", "desert", "diet", "dose", "draft", "drum",
        "duck", "elbow", "stuff", "milk", "sweat", "transport", "waste", "iron",
        "grace", "shame", "trust", "salt", "gas", "oil", "water", "sleep",
        "snow", "air", "power", "pity", "cheer", "delight", "boast", "disgrace",
        "dread", "land", "time", "home",
        "seem", "stand", "drink", "shut", "quit", "bet", "dig", "bleed",
        "cough", "sneeze", "scream", "text", "click", "scroll", "browse", "abandon",
        "abuse", "access", "ache", "affirm", "aggravate", "agitate", "aid", "align",
        "allot", "alter", "alternate", "amend", "amuse", "analyze", "anchor", "anger",
        "animate", "archive", "arouse", "ascend", "assert", "attribute", "await", "awaken",
        "babysit", "backfire", "baffle", "bail", "bandage", "banish", "baptize", "bar",
        "bark", "bash", "bat", "bathe", "batter", "beam", "beep", "betray",
        "bid", "blend", "blink", "blog", "blot", "bluff", "blush", "bolt",
        "bomb", "bond", "bookmark", "brace", "braid", "brake", "brand", "breach",
        "brew", "bribe", "broaden", "bruise", "buckle", "budge", "bully", "bump",
        "burden", "bust", "buzz", "bypass", "calibrate", "campaign", "cap", "capitalize",
        "carve", "cash", "catalog", "cater", "cease", "censor", "certify", "chant",
        "cherish", "chill", "chip", "clarify", "cling", "clip", "coincide", "collide",
        "commute", "compel", "complement", "compromise", "conceal", "concede", "condemn", "confide",
        "conflict", "confront", "congratulate", "contemplate", "contend", "convey", "convince", "cope",
        "corrupt", "crumble", "curse", "customize", "dampen", "dazzle", "decline", "defy",
        "demolish", "denounce", "deprive", "descend", "despair", "devote", "dine", "dip",
        "discard", "ditch", "dump", "dust", "dye", "ease", "elaborate", "elevate",
        "embark", "embrace", "emerge", "emit", "empower", "enact", "enchant", "enclose",
        "endorse", "endure", "enlarge", "enrich", "enroll", "envision", "envy", "erect",
        "erode", "erupt", "evacuate", "evade", "evoke", "evolve", "exaggerate", "exceed",
        "exhibit", "expire", "fasten", "fertilize", "finalize", "flatter", "flick", "flirt",
        "flutter", "foil", "forbid", "forecast", "foresee", "forward", "foster", "found",
        "frame", "fulfil", "furnish", "fuss", "gamble", "giggle", "glare", "glide",
        "glimpse", "glitter", "glow", "glue", "gossip", "grind", "grip", "groan",
        "hail", "halt", "hammer", "harass", "hover", "howl", "hum", "hush",
        "improvise", "incorporate", "induce", "infect", "inflate", "interfere", "invade", "jail",
        "jam", "knit", "leap", "lecture", "legalize", "leverage", "liberate", "license",
        "lick", "limp", "linger", "loan", "log", "loosen", "lounge", "manipulate",
        "mediate", "medicate", "memorize", "merge", "migrate", "modernize", "motivate", "murmur",
        "mutter", "nap", "narrate", "neglect", "normalize", "nurture", "omit", "outline",
        "overflow", "overlap", "overlook", "paddle", "pamper", "parade", "pardon", "paste",
        "patch", "peek", "peel", "peep", "penetrate", "perceive", "persist", "pet",
        "pin", "pitch", "plead", "pledge", "plunge", "poke", "ponder", "pop",
        "pose", "post", "praise", "preach", "prove", "provoke", "pump", "queue",
        "quote", "rattle", "rebel", "recall", "refer", "refrain", "refresh", "rinse",
        "roast", "rotate", "ruin", "sacrifice", "salute", "scan", "scatter", "scold",
        "shed", "shrug", "sip", "skip", "slap", "snap", "sniff", "soak",
        "spare", "spin", "spit", "split", "spoil", "stain", "stumble", "submit",
        "tackle", "tag", "tame", "target", "tease", "tempt", "terrify", "tickle",
        "tilt", "toast", "toss", "tow", "trim", "tutor", "undergo", "underline",
        "unfold", "upset", "vacuum", "veto", "vomit", "vow", "wiggle", "wink",
        "wrinkle", "yank", "yearn", "zigzag",
    ).distinct()

    // ------------------------------------------------------------
    // Regular verbs for past -ed
    // الأفعال المنتظمة وحدها لماضي ed؛ غير المنتظمة خارجها فلا تخرج صيغة خاطئة.
    // ------------------------------------------------------------
    // أفعال منتظمة وحدها لماضي ed.
    private val regularVerbs = setOf(
        "walk", "study", "play", "watch", "wash", "fix", "work", "live",
        "love", "help", "start", "stop", "plan", "travel", "die", "lie",
        "tie", "dance", "learn", "listen", "talk", "call", "ask", "answer",
        "open", "close", "wait", "need", "want", "like", "look", "use",
        "try", "carry", "cry", "enjoy", "stay", "visit", "finish", "change",
        "move", "show", "happen", "provide", "continue", "follow", "create", "allow",
        "add", "offer", "remember", "consider", "appear", "serve", "expect", "reach",
        "remain", "suggest", "raise", "pass", "require", "report", "decide", "pull",
        "return", "explain", "hope", "develop", "receive", "agree", "support", "produce",
        "cover", "cause", "point", "realize", "place", "involve", "smile", "prepare",
        "join", "suffer", "announce", "thank", "introduce", "marry", "push", "save",
        "perform", "worry", "pick", "argue", "check", "arrive", "laugh", "notice",
        "imagine", "replace", "describe", "wonder", "search", "accept", "enter", "share",
        "reduce", "deliver", "collect", "affect", "recognize", "tend", "exist", "protect",
        "damage", "control", "cross", "mention", "attack", "claim", "remove", "confirm",
        "depend", "compare", "fail", "avoid", "manage", "encourage", "admit", "belong",
        "repair", "improve", "release", "refuse", "handle", "invite", "repeat", "examine",
        "survive", "escape", "pretend", "connect", "warn", "prefer", "discover", "complain",
        "divide", "rely", "apply", "identify", "achieve", "act", "adapt", "address",
        "admire", "adopt", "advance", "advise", "afford", "aim", "alarm", "alert",
        "apologize", "appeal", "appoint", "appreciate", "approach", "approve", "arrange", "arrest",
        "assign", "assist", "assume", "attach", "attempt", "attend", "attract", "bake",
        "balance", "ban", "base", "beg", "behave", "blame", "bless", "blind",
        "block", "boil", "borrow", "bother", "bounce", "bow", "branch", "breathe",
        "brush", "bury", "calculate", "calm", "camp", "cancel", "care", "celebrate",
        "challenge", "charge", "chase", "cheat", "chew", "chop", "clap", "clean",
        "clear", "climb", "comb", "command", "comment", "commit", "communicate", "compete",
        "complete", "concentrate", "concern", "conclude", "conduct", "consist", "contain", "cook",
        "copy", "correct", "count", "crack", "crash", "crush", "cure", "debate",
        "decay", "decorate", "delay", "demand", "deny", "design", "destroy", "detect",
        "dial", "disappear", "disappoint", "discuss", "dismiss", "display", "drag", "drain",
        "dress", "elect", "farm", "form", "gain", "hunt", "install", "invent",
        "measure", "name", "own", "paint", "predict", "prevent", "print", "respect",
        "suit", "touch", "train", "turn", "unite", "view", "wipe", "wrestle",
        "yawn", "zip", "zoom", "drift", "drill", "drip", "drown", "earn",
        "edit", "educate", "embarrass", "employ", "enable", "engage", "enhance", "ensure",
        "entertain", "excite", "expand", "abolish", "absorb", "accelerate", "accommodate", "accompany",
        "accomplish", "accumulate", "accuse", "acknowledge", "acquire", "activate", "adjust", "administer",
        "advertise", "advocate", "allocate", "annoy", "anticipate", "applaud", "assemble", "assess",
        "associate", "assure", "audit", "authorize", "automate", "award", "bargain", "benefit",
        "book", "boost", "bridge", "budget", "burn", "capture", "characterize", "cite",
        "classify", "code", "collapse", "combine", "compile", "compose", "comprehend", "compute",
        "confess", "consent", "construct", "consult", "consume", "contact", "contract", "contrast",
        "contribute", "convert", "cooperate", "coordinate", "correspond", "crawl", "criticize", "cultivate",
        "dare", "deceive", "declare", "decrease", "dedicate", "defeat", "defend", "define",
        "delete", "demonstrate", "depart", "deploy", "deposit", "derive", "deserve", "detach",
        "determine", "differ", "differentiate", "diminish", "dispose", "dispute", "distinguish", "distribute",
        "disturb", "dive", "divorce", "document", "dominate", "donate", "download", "dream",
        "eliminate", "emphasize", "encounter", "enforce", "erase", "establish", "estimate", "evaluate",
        "exclude", "execute", "exhaust", "explode", "exploit", "explore", "export", "expose",
        "express", "extend", "extract", "facilitate", "fade", "fetch", "figure", "fill",
        "filter", "finance", "float", "focus", "formulate", "frighten", "fry", "function",
        "fund", "generate", "govern", "graduate", "grant", "grasp", "greet", "guarantee",
        "harvest", "heal", "hesitate", "highlight", "hire", "ignore", "illustrate", "imitate",
        "implement", "imply", "import", "impose", "include", "indicate", "inform", "inherit",
        "initiate", "inject", "injure", "inquire", "insert", "insist", "inspect", "inspire",
        "instruct", "insult", "insure", "integrate", "intend", "interact", "interpret", "interrupt",
        "interview", "invest", "investigate", "issue", "justify", "lack", "launch", "level",
        "locate", "lower", "maintain", "manufacture", "melt", "mimic", "minimize", "mix",
        "modify", "monitor", "multiply", "murder", "negotiate", "notify", "obey", "observe",
        "obtain", "occupy", "offend", "operate", "oppose", "organize", "originate", "owe",
        "panic", "participate", "persuade", "photograph", "picnic", "please", "polish", "pollute",
        "possess", "postpone", "pour", "practice", "preserve", "proceed", "process", "promote",
        "pronounce", "propose", "protest", "punish", "purchase", "pursue", "qualify", "recommend",
        "recover", "recruit", "reflect", "reform", "regulate", "reject", "relate", "relax",
        "remind", "render", "represent", "resemble", "reserve", "resist", "resolve", "respond",
        "restore", "restrict", "retain", "retire", "reveal", "revise", "satisfy", "scare",
        "schedule", "secure", "select", "separate", "settle", "shape", "shift", "signify",
        "simplify", "smell", "solve", "specify", "strengthen", "succeed", "summarize", "suppose",
        "surrender", "surround", "sustain", "symbolize", "threaten", "tighten", "tolerate", "trace",
        "transform", "translate", "treat", "trigger", "unify", "unlock", "upgrade", "upload",
        "urge", "utilize", "vary", "verify", "weigh", "witness", "yield", "permit",
        "occur", "equip", "grab", "chat", "rob", "hug", "nod", "pat",
        "pinch", "plug", "stir", "strap", "trot", "tug", "detail", "disable",
        "discipline", "interest", "isolate", "limit", "mark", "amaze", "bore", "charm",
        "complicate", "confuse", "depress", "disgust", "fascinate", "miss", "overwhelm", "refine",
        "surprise", "tire", "avail", "comfort", "fashion", "adore", "profit", "pray",
        "wander", "wed", "friend", "shop", "store", "question", "right", "head",
        "end", "face", "force", "park", "average", "cloud", "colour", "date",
        "doubt", "drop", "exchange", "excuse", "exercise", "fault", "fear", "feature",
        "file", "film", "fire", "firm", "fish", "flash", "flavour", "flood",
        "flow", "fold", "gaze", "glance", "grin", "guard", "guess", "guide",
        "hand", "harm", "hate", "heat", "hurry", "increase", "influence", "joke",
        "judge", "jump", "kick", "kiss", "knock", "label", "lift", "link",
        "load", "lock", "march", "match", "matter", "mind", "model", "note",
        "order", "pack", "pain", "paper", "part", "pause", "phone", "plant",
        "plot", "present", "press", "price", "promise", "race", "rain", "regard",
        "register", "regret", "rent", "reply", "request", "rescue", "rest", "review",
        "reward", "risk", "rock", "roll", "rub", "rule", "rush", "sack",
        "sail", "scratch", "seat", "sense", "shelter", "shock", "shout", "sigh",
        "sign", "signal", "sin", "ski", "slip", "smoke", "sort", "sound",
        "spell", "spill", "spot", "squeeze", "stare", "step", "stress", "stretch",
        "strip", "stroke", "struggle", "supply", "suspect", "swallow", "switch", "tap",
        "taste", "test", "tip", "tour", "trade", "trap", "trick", "trip",
        "trouble", "twist", "type", "update", "voice", "vote", "wave", "welcome",
        "whisper", "whistle", "wire", "wish", "wrap", "wreck", "yell", "account",
        "age", "amount", "angle", "arm", "author", "state", "group", "program",
        "number", "eye", "side", "house", "service", "line", "team", "kid",
        "back", "parent", "party", "result", "market", "experience", "class", "field",
        "rate", "drug", "message", "baby", "tree", "source", "chance", "table",
        "picture", "size", "season", "holiday", "weekend", "pound", "tax", "bill",
        "battle", "shadow", "doctor", "nurse", "partner", "soldier", "engineer", "minister",
        "master", "flower", "beach", "bank", "station", "wall", "floor", "corner",
        "centre", "edge", "top", "bottom", "ground", "star", "storm", "garden",
        "video", "shoulder", "skin", "lunch", "dish", "chair", "clock", "key",
        "bag", "box", "bottle", "bowl", "fork", "bicycle", "bus", "boat",
        "ship", "taxi", "wheel", "pen", "pencil", "coat", "button", "pocket",
        "skirt", "belt", "project", "subject", "toy", "card", "ticket", "map",
        "distance", "speed", "pride", "will", "humour", "labour", "harbour", "border",
        "mask", "summer", "winter", "page", "email", "stone", "tail", "wing",
        "root", "seed", "curl", "board", "boot", "bubble", "bundle", "cable",
        "captain", "cart", "cave", "chain", "channel", "chart", "circle", "coach",
        "coast", "coin", "condition", "contest", "couple", "craft", "crop", "crowd",
        "curve", "cycle", "dawn", "desert", "diet", "dose", "draft", "drum",
        "duck", "elbow", "stuff", "milk", "sweat", "transport", "waste", "iron",
        "grace", "shame", "trust", "salt", "gas", "oil", "water", "snow",
        "air", "power", "pity", "cheer", "delight", "boast", "disgrace", "dread",
        "land", "time", "home",
        "seem", "cough", "sneeze", "scream", "text", "click", "scroll", "browse",
        "abandon", "abuse", "access", "ache", "affirm", "aggravate", "agitate", "aid",
        "align", "allot", "alter", "alternate", "amend", "amuse", "analyze", "anchor",
        "anger", "animate", "archive", "arouse", "ascend", "assert", "attribute", "await",
        "awaken", "backfire", "baffle", "bail", "bandage", "banish", "baptize", "bar",
        "bark", "bash", "bat", "bathe", "batter", "beam", "beep", "betray",
        "blend", "blink", "blog", "blot", "bluff", "blush", "bolt", "bomb",
        "bond", "bookmark", "brace", "braid", "brake", "brand", "breach", "brew",
        "bribe", "broaden", "bruise", "buckle", "budge", "bully", "bump", "burden",
        "bust", "buzz", "bypass", "calibrate", "campaign", "cap", "capitalize", "carve",
        "cash", "catalog", "cater", "cease", "censor", "certify", "chant", "cherish",
        "chill", "chip", "clarify", "clip", "coincide", "collide", "commute", "compel",
        "complement", "compromise", "conceal", "concede", "condemn", "confide", "conflict", "confront",
        "congratulate", "contemplate", "contend", "convey", "convince", "cope", "corrupt", "crumble",
        "curse", "customize", "dampen", "dazzle", "decline", "defy", "demolish", "denounce",
        "deprive", "descend", "despair", "devote", "dine", "dip", "discard", "ditch",
        "dump", "dust", "dye", "ease", "elaborate", "elevate", "embark", "embrace",
        "emerge", "emit", "empower", "enact", "enchant", "enclose", "endorse", "endure",
        "enlarge", "enrich", "enroll", "envision", "envy", "erect", "erode", "erupt",
        "evacuate", "evade", "evoke", "evolve", "exaggerate", "exceed", "exhibit", "expire",
        "fasten", "fertilize", "finalize", "flatter", "flick", "flirt", "flutter", "foil",
        "forecast", "forward", "foster", "found", "frame", "fulfil", "furnish", "fuss",
        "gamble", "giggle", "glare", "glide", "glimpse", "glitter", "glow", "glue",
        "gossip", "grip", "groan", "hail", "halt", "hammer", "harass", "hover",
        "howl", "hum", "hush", "improvise", "incorporate", "induce", "infect", "inflate",
        "interfere", "invade", "jail", "jam", "knit", "leap", "lecture", "legalize",
        "leverage", "liberate", "license", "lick", "limp", "linger", "loan", "log",
        "loosen", "lounge", "manipulate", "mediate", "medicate", "memorize", "merge", "migrate",
        "modernize", "motivate", "murmur", "mutter", "nap", "narrate", "neglect", "normalize",
        "nurture", "omit", "outline", "overflow", "overlap", "overlook", "paddle", "pamper",
        "parade", "pardon", "paste", "patch", "peek", "peel", "peep", "penetrate",
        "perceive", "persist", "pet", "pin", "pitch", "plead", "pledge", "plunge",
        "poke", "ponder", "pop", "pose", "post", "praise", "preach", "prove",
        "provoke", "pump", "queue", "quote", "rattle", "rebel", "recall", "refer",
        "refrain", "refresh", "rinse", "roast", "rotate", "ruin", "sacrifice", "salute",
        "scan", "scatter", "scold", "shrug", "sip", "skip", "slap", "snap",
        "sniff", "soak", "spare", "spoil", "stain", "stumble", "submit", "tackle",
        "tag", "tame", "target", "tease", "tempt", "terrify", "tickle", "tilt",
        "toast", "toss", "tow", "trim", "tutor", "underline", "unfold", "vacuum",
        "veto", "vomit", "vow", "wiggle", "wink", "wrinkle", "yank", "yearn",
        "zigzag",
    )

    // ------------------------------------------------------------
    // Verbs taking re- prefix
    // أفعال تقبل سابقة الإعادة re وتُستخدم بها فعلاً.
    // ------------------------------------------------------------
    // أفعال تقبل re الإعادة وتُستخدم بها.
    private val reVerbs = setOf(
        "write", "read", "build", "do", "make", "take", "use", "play",
        "open", "start", "check", "consider", "enter", "join", "name", "place",
        "print", "sell", "send", "set", "think", "turn", "visit", "cover",
        "create", "design", "elect", "form", "gain", "install", "invent", "pay",
        "produce", "record", "tell", "try", "unite", "view", "arrange", "attach",
        "connect", "decorate", "discover", "examine", "paint", "tie", "train", "bind",
        "cast", "freeze", "weave", "wind", "activate", "allocate", "assemble", "assess",
        "book", "capture", "classify", "code", "compose", "construct", "define", "deploy",
        "distribute", "establish", "evaluate", "fill", "finance", "focus", "fund", "generate",
        "hire", "interpret", "issue", "launch", "locate", "mix", "negotiate", "organize",
        "process", "qualify", "schedule", "shape", "trace", "weigh", "type", "map",
        "house", "plant", "pack", "wrap", "seat", "wire", "test", "boot",
        "draft", "label", "model", "price",
        "dig", "text", "affirm", "align", "allot", "analyze", "anchor", "animate",
        "ascend", "assert", "attribute", "awaken", "bandage", "baptize", "bid", "blend",
        "blog", "bond", "braid", "brand", "brew", "buckle", "calibrate", "capitalize",
        "catalog", "certify", "chill", "clip", "dip", "dye", "embark", "emerge",
        "emit", "enact", "enroll", "erect", "fasten", "fertilize", "forecast", "forward",
        "found", "frame", "furnish", "glue", "grind", "grip", "incorporate", "infect",
        "inflate", "invade", "knit", "legalize", "license", "loan", "log", "memorize",
        "merge", "normalize", "paste", "patch", "pin", "pitch", "pledge", "post",
        "queue", "quote", "scan", "spin", "split", "stain", "submit", "tag",
        "target", "toast", "trim",
    )

    // ------------------------------------------------------------
    // Verbs taking -able suffix
    // أفعال تقبل لاحقة القابلية able وتُستخدم بها فعلاً.
    // ------------------------------------------------------------
    // أفعال تقبل able القابلية وتُستخدم بها.
    private val ableVerbs = setOf(
        "read", "write", "use", "love", "move", "accept", "avoid", "believe",
        "change", "compare", "consider", "control", "count", "depend", "desire", "enjoy",
        "notice", "prevent", "rely", "remark", "remove", "replace", "respect", "value",
        "wash", "work", "manage", "measure", "reason", "suit", "touch", "adapt",
        "afford", "assign", "break", "check", "choose", "clean", "clear", "collect",
        "complete", "connect", "correct", "drive", "fix", "avail", "comfort", "adore",
        "limit", "market", "tax", "rent", "book",
        "drink", "text", "click", "scroll", "browse", "alter", "amend", "analyze",
        "animate", "archive", "attribute", "bail", "blend", "bond", "bookmark", "brand",
        "bribe", "calibrate", "capitalize", "carve", "cash", "censor", "certify", "commute",
        "condemn", "convey", "customize", "decline", "discard", "endorse", "endure", "enlarge",
        "envy", "evolve", "fertilize", "forward", "improvise", "incorporate", "inflate", "license",
        "lick", "loan", "manipulate", "memorize", "normalize", "pardon", "patch", "peel",
        "penetrate", "perceive", "post", "prove", "quote", "recall", "refer", "rinse",
        "rotate", "tame", "target", "tilt", "tow", "unfold", "veto",
    )

    // ------------------------------------------------------------
    // Verbs taking agent -er suffix
    // أفعال اسم فاعلها بلاحقة er ويُستخدم فعلاً.
    // ------------------------------------------------------------
    // أفعال اسم فاعلها بـ er ويُستخدم.
    private val agentErVerbs = setOf(
        "teach", "write", "drive", "dance", "run", "swim", "read", "learn",
        "speak", "listen", "talk", "call", "help", "work", "play", "sing",
        "build", "lead", "manage", "own", "paint", "print", "report", "sell",
        "send", "serve", "support", "travel", "visit", "wait", "win", "buy", "catch",
        "clean", "cook", "draw", "farm", "fight", "follow", "hunt", "keep",
        "kill", "make", "produce", "protect", "publish", "record", "repair", "save",
        "search", "start", "stop", "take", "think", "train", "use", "watch",
        "wear", "wonder", "bake", "camp", "carry", "climb", "copy", "design",
        "develop", "discover", "dress", "examine", "perform", "spend", "walk", "wash",
        "mark", "charm", "comfort", "pray", "wander", "bank", "garden", "box",
        "ski", "trade", "vote", "joke", "whisper", "drum", "present", "review",
        "rescue", "sign", "strike", "supply", "taste", "test", "shop", "hate",
        
        "drink", "quit", "dig", "text", "click", "browse", "abuse", "analyze",
        "archive", "babysit", "baptize", "bat", "bathe", "batter", "betray", "bid",
        "blend", "blog", "blot", "bluff", "bomb", "brew", "bribe", "bust",
        "buzz", "campaign", "carve", "catalog", "cater", "certify", "chant", "chill",
        "clarify", "clip", "collide", "commute", "conceal", "contend", "customize", "dampen",
        "dine", "dip", "dump", "dust", "dye", "emit", "enchant", "endorse",
        "evade", "fasten", "fertilize", "flatter", "forecast", "forward", "found", "frame",
        "gamble", "glide", "grind", "grip", "harass", "howl", "improvise", "induce",
        "invade", "jail", "jam", "knit", "lecture", "loan", "log", "lounge",
        "normalize", "nurture", "paddle", "peel", "pitch", "plunge", "pop", "pose",
        "post", "preach", "refer", "roast", "scan", "skip", "sniff", "spin",
        "split", "spoil", "submit", "tackle", "tag", "tame", "tease", "toast",
        "trim",
    )

    // ------------------------------------------------------------
    // SECTION 2: COUNTABLE NOUNS
    // قسم الأسماء المعدودة: للجمع والملكية فقط، وغير المعدود وغير منتظم الجمع خارجها.
    // ------------------------------------------------------------
    // ===== قسم الأسماء المعدودة =====
    // للجمع والملكية فقط؛ ما يصلح فعلاً بنفس اللفظ نُقل إلى الأفعال.
    // غير المعدود وغير المنتظم الجمع خارجها.
    private val countableNouns = listOf(
        "life", "job", "kind", "brain", "breath", "chemical", "chief", "current",
        "debt", "duty", "effort", "error", "event", "expert", "expression", "female",
        "future", "hat", "heart", "joy", "junior", "middle", "moral", "native",
        "patient", "plain", "representative", "resident", "secret", "skill", "speech", "standard",
        "success", "sweet", "thought", "uniform", "accident", "activity", "actor", "actress",
        "adult", "adventure", "affair", "afternoon", "agent", "agreement", "album", "ankle",
        "anniversary", "apartment", "application", "appointment", "army", "arrangement", "arrow", "article",
        "artist", "aspect", "assistant", "athlete", "attitude", "audience", "autumn", "year",
        "day", "way", "thing", "world", "family", "student", "country", "problem",
        "week", "government", "night", "area", "story", "fact", "month", "business",
        "hour", "member", "car", "city", "community", "idea", "office", "door",
        "morning", "girl", "boy", "moment", "policy", "nation", "college", "death",
        "development", "role", "son", "relationship", "town", "road", "difference", "technology",
        "sister", "hospital", "language", "song", "example", "evening", "decision", "choice",
        "opportunity", "possibility", "failure", "opinion", "belief", "emotion", "character", "university",
        "dollar", "victory", "crime", "marriage", "goal", "memory", "soul", "daughter",
        "brother", "uncle", "aunt", "customer", "enemy", "employee", "king", "president",
        "god", "grandmother", "grandfather", "lady", "animal", "cat", "elephant", "island",
        "mountain", "river", "lake", "sea", "ocean", "village", "kitchen", "bathroom",
        "bedroom", "hotel", "restaurant", "airport", "library", "church", "window", "street",
        "magazine", "website", "photo", "ear", "apple", "banana", "orange", "lemon",
        "meal", "dinner", "vegetable", "desk", "lamp", "engine", "newspaper", "shirt",
        "jacket", "glove", "solution", "society", "religion", "science", "lesson", "exam",
        "theory", "flight", "direction", "temperature", "length", "height", "width", "treatment",
        "injury", "material", "quality", "quantity", "responsibility", "authority", "election", "spring",
        "dictionary", "basket", "bean", "blade", "bullet", "camera", "candle", "canvas",
        "capital", "chest", "cigarette", "citizen", "client", "colleague", "column", "comedy",
        "component", "concept", "concert", "conference", "congress", "context", "cookie", "council",
        "county", "cousin", "critic", "decade", "degree", "department", "deputy", "device",
        "diamond", "disease", "domain", "dove", "dozen", "drama", "element", "elevator",
        "elite", "envelope", "sleeve", "art", "defence", "law", "company", "system",
        "scientist", "sky", "path", "century", "episode", "cell", "chapter", "word",
        "mother", "father", "bone", "fruit", "joint", "mouth", "purpose", "spoon",
        "weight", "journey", "school", "case", "room", "game", "minute", "body",
        "war", "effect", "image", "dog", "letter", "birth", "resource", "spirit",
        "sex", "husband", "neighbour", "guest", "queen", "lawyer", "bird", "horse",
        "chicken", "monkey", "rabbit", "roof", "sun", "moon", "forest", "nose",
        "tongue", "neck", "finger", "leg", "knee", "beard", "egg", "cake",
        "breakfast", "bed", "cup", "glass", "plate", "machine", "plane", "truck",
        "shoe", "sock", "collar", "culture", "course", "sport", "ball", "gift",
        "fate", "clue", "tool", "noise", "bell", "berry", "brick", "calendar",
        "carpet", "castle", "clerk", "couch", "crew", "curtain", "diagram", "dialogue",
        "dimension", "doll", "sorrow",
        "lot", "industry", "nature", "officer", "product", "director", "discussion", "situation",
        "republic", "movie", "prince", "princess", "mayor", "governor", "senator", "pupil",
        "professor", "secretary", "tourist", "passenger", "stranger", "victim", "prisoner", "detective",
        "jury", "prison", "punishment", "weapon", "gun", "danger", "sympathy", "anxiety",
        "pleasure", "tradition", "custom", "habit", "generation", "population", "economy", "environment",
        "climate", "energy", "protein", "vitamin", "mineral", "earthquake", "valley", "hill",
        "grape", "strawberry", "cherry", "onion", "carrot", "lamb", "sauce", "salad",
        "pizza", "recipe", "ingredient", "menu", "vision", "nightmare", "rhythm", "poem",
        "novel", "theatre", "festival", "scene", "musician", "editor", "visitor", "passport",
        "vehicle", "forehead", "cheek", "chin", "lip", "jaw", "throat", "eyebrow",
        "waist", "hip", "heel", "palm", "thumb", "muscle", "nerve", "vein",
        "lung", "liver", "kidney", "skull", "toe", "fever", "virus", "infection",
        "allergy", "symptom", "vaccine", "surgery", "operation", "therapy", "clinic", "pharmacy",
        "dentist", "surgeon", "physician", "pill", "headache", "strength", "friendship", "membership",
        "stair", "sofa", "scandal", "oven", "fridge", "television", "sector", "laptop",
        "scope", "keyboard", "battery", "towel", "toothbrush", "necklace", "pattern", "competition",
        "stadium", "gym", "medal", "birthday", "wedding", "funeral", "ceremony", "celebration",
        "invitation", "parliament", "democracy", "kingdom", "empire", "depression", "session", "tension",
        "mood", "goat", "pig", "lion", "tiger", "fox", "rat", "frog",
        "turtle", "shark", "whale", "dolphin", "penguin", "owl", "eagle", "butterfly",
        "bee", "ant", "spider", "mosquito", "insect", "monster", "angel", "devil",
        "planet", "rainbow", "alphabet", "vocabulary", "certificate", "percentage", "ability", "achievement",
        "action", "advantage", "advertisement", "agency", "appearance", "argument", "association", "candidate",
        "category", "dad", "mum", "guy", "item", "method", "period", "region",
        "section", "status", "task", "title", "topic", "union", "unit", "version",
        "volume", "zoo", "hall", "hole", "gate", "fee", "loss", "manner",
        "museum", "occasion", "option", "origin", "outcome", "panel", "passion", "penny",
        "piano", "portion", "principle", "priority", "procedure", "profession", "property", "proposal",
        "reaction", "reality", "recovery", "reduction", "seminar", "reflection", "regulation", "remainder",
        "replacement", "reputation", "requirement", "resolution", "response", "revenue", "revolution", "rose",
        "routine", "salary", "sale", "fright", "insight", "talent",
    )

    // ------------------------------------------------------------
    // Uncountable and irregular-plural nouns
    // أسماء غير معدودة أو جمعها غير منتظم: أصول بلا دالة جمع.
    // ------------------------------------------------------------
    // أسماء غير معدودة أو جمعها غير منتظم: أصول بلا دالة جمع.
    private val plainNouns = listOf(
        "worth", "deer", "maximum", "medium", "minimum", "potential", "hair", "faith",
        "peace", "mercy", "truth", "youth", "security", "history", "medicine", "behaviour",
        "meat", "food", "liquid", "tooth", "freedom", "magic", "sugar", "soup",
        "juice", "blood",
        "people", "person", "woman", "man", "money", "information", "health", "education",
        "foot", "evidence", "attention", "data", "news", "music", "north", "south",
        "east", "west", "half", "thief", "safety", "courage", "patience", "honesty",
        "gratitude", "guilt", "relief", "excitement", "agriculture", "traffic", "wealth", "poverty",
        "furniture", "equipment", "luggage", "homework", "knowledge", "advice", "pollution", "electricity",
        "lightning", "grass", "rice", "bread", "cheese", "beef", "pork", "flour",
        "pasta", "chocolate", "coffee", "tea", "beer", "wine", "alcohol", "cafe",
        "imagination", "laughter", "satisfaction", "literature", "poetry", "calf", "flu", "cancer",
        "diabetes", "asthma", "childhood", "shelf", "mouse", "soap", "jewellery", "underwear",
        "clothes", "football", "basketball", "tennis", "golf", "confidence", "sheep", "heaven",
        "hell", "earth", "sunshine", "soil", "dirt", "wood", "metal", "plastic",
        "cloth", "leather", "cotton", "wool", "gold", "silver", "steel", "grammar",
        "mathematics", "geography", "biology", "chemistry", "physics", "economics", "politics", "philosophy",
        "psychology", "justice", "luck", "oxygen", "privacy", "protection", "resistance", "internet",
        "remorse", "tact",
    )

    // ------------------------------------------------------------
    // Nouns taking -ful suffix
    // أسماء تقبل لاحقة ful وتُستخدم بها فعلاً.
    // ------------------------------------------------------------
    // أسماء تقبل ful وless أو أحدهما وتُستخدم به.
    private val fulNouns = setOf(
        "beauty", "hope", "care", "help", "use", "wonder", "power", "thank",
        "pain", "peace", "joy", "play", "skill", "success", "thought", "truth",
        "waste", "mercy", "pity", "plenty", "duty", "harm", "meaning", "purpose",
        "respect", "shame", "taste", "trust", "cheer", "delight", "doubt", "event",
        "faith", "fear", "force", "grace", "hand", "mouth", "need", "rest",
        "spoon", "stress", "watch", "youth", "bliss", "boast", "colour", "disgrace",
        "dread", "fruit", "hate", "sorrow", "resource", "soul", "master", "fate",
        "prayer", "pride", "will", "law",
        "fright", "insight", "remorse", "tact",
    )
    // ------------------------------------------------------------
    // Nouns taking -less suffix
    // أسماء تقبل لاحقة less وتُستخدم بها فعلاً.
    // ------------------------------------------------------------
    private val lessNouns = setOf(
        "hope", "care", "help", "use", "power", "pain", "home", "job",
        "meaning", "purpose", "shame", "taste", "thought", "value", "weight", "wire",
        "worth", "end", "fear", "harm", "heart", "land", "life", "limit",
        "mind", "name", "need", "point", "rest", "sense", "sleep", "speech",
        "spot", "time", "word", "effort", "flaw", "hair", "law", "child",
        "friend", "sleeve", "tooth", "air", "art", "blood", "bone", "brain",
        "breath", "cloud", "colour", "comfort", "defence", "doubt", "expression", "faith",
        "feature", "flavour", "form", "fruit", "head", "paper", "price", "voice",
        "state", "number", "eye", "house", "car", "back", "parent", "door",
        "nation", "death", "class", "drug", "son", "road", "tree", "image",
        "song", "letter", "emotion", "character", "dream", "goal", "memory", "spirit",
        "soul", "sex", "shadow", "god", "horse", "flower", "church", "window",
        "roof", "edge", "top", "bottom", "ground", "sun", "moon", "star",
        "wind", "forest", "gas", "oil", "ear", "tongue", "neck", "shoulder",
        "finger", "leg", "skin", "beard", "food", "egg", "sugar", "salt",
        "meat", "key", "bag", "engine", "shirt", "shoe", "coat", "button",
        "pocket", "ring", "sock", "belt", "collar", "culture", "religion", "flight",
        "ticket", "map", "direction", "humour", "border", "clue", "mask", "stone",
        "tail", "wing", "path", "noise", "root", "seed",
        "guilt", "remorse", "tact", "talent",
    )

    // ------------------------------------------------------------
    // SECTION 3: ADJECTIVES
    // قسم الصفات: أصول الصفات، وكل صفة في دوالها التي تقبلها وتُستخدم فيها فقط.
    // ------------------------------------------------------------
    // ===== قسم الصفات =====
    // صفات قصيرة قابلة للتفضيل بـ er/est.
    private val gradableAdjectives = listOf(
        "big", "small", "happy", "quick", "slow", "fast", "easy", "hard",
        "hot", "cold", "warm", "cool", "new", "old", "young", "long",
        "short", "high", "low", "strong", "weak", "rich", "poor", "clean",
        "dirty", "busy", "free", "ready", "early", "late", "sad", "angry",
        "hungry", "thirsty", "healthy", "wealthy", "lucky", "pretty", "funny", "heavy",
        "light", "dark", "bright", "soft", "loud", "quiet", "polite", "simple",
        "gentle", "true", "large", "great", "good", "near", "deep", "wide",
        "narrow", "thick", "thin", "fat", "tall", "full", "empty", "safe",
        "dangerous", "famous", "serious", "important", "different", "similar", "special", "general",
        "local", "national", "natural", "normal", "regular", "popular", "necessary", "responsible",
        "obvious", "previous", "various", "curious", "nervous", "jealous", "conscious", "delicious",
        "anxious", "certain", "possible", "whole", "basic", "public", "final", "real",
        "able", "likely", "welcome", "aware", "afraid", "alive", "alone", "absent",
        "absolute", "accurate", "active", "actual", "acute", "adequate", "alert", "appropriate",
        "approximate", "arbitrary", "artificial", "attractive", "automatic", "average", "awful", "awkward",
        "bitter", "blank", "blind", "bold", "brave", "brief", "brilliant", "broad",
        "broken", "calm", "capable", "casual", "cautious", "central", "cheap", "chemical",
        "chief", "civil", "classic", "clear", "clever", "close", "collective", "commercial",
        "common", "compact", "complete", "complex", "comprehensive", "confident", "consistent", "constant",
        "content", "continuous", "convenient", "conventional", "cooperative", "correct", "crazy", "creative",
        "critical", "crucial", "cruel", "cultural", "current", "cute", "damp", "deaf",
        "decent", "definite", "delicate", "democratic", "dense", "dependent", "desperate", "difficult",
        "dim", "direct", "discrete", "distinct", "diverse", "dizzy", "domestic", "dominant",
        "dramatic", "dry", "dull", "eager", "economic", "effective", "efficient", "elastic",
        "elegant", "emotional", "enormous", "enthusiastic", "entire", "equal", "essential", "ethical",
        "evident", "exact", "excellent", "exceptional", "exclusive", "expensive", "expert", "explicit",
        "extensive", "external", "extreme", "faint", "fair", "false", "familiar", "fancy",
        "fantastic", "fatal", "favourite", "feeble", "female", "fierce", "financial", "fine",
        "firm", "first", "fit", "flat", "flexible", "fluent", "fond", "foolish",
        "foreign", "formal", "fortunate", "fragile", "frequent", "fresh", "frozen", "fundamental",
        "furious", "future", "generous", "genuine", "glad", "global", "glorious", "gorgeous",
        "grateful", "greedy", "grim", "guilty", "harsh", "hidden", "holy", "honest",
        "horrible", "huge", "human", "humble", "ideal", "identical", "idle", "ignorant",
        "illegal", "immediate", "immense", "impatient", "implicit", "impressive", "independent", "individual",
        "industrial", "inevitable", "informal", "inherent", "initial", "innocent", "innovative", "insane",
        "insecure", "instant", "intellectual", "intelligent", "intense", "intensive", "internal", "international",
        "intimate", "invisible", "ironic", "joint", "junior", "just", "keen", "kind",
        "known", "lame", "last", "lazy", "lean", "legal", "legitimate", "liquid",
        "little", "loose", "loyal", "mad", "magic", "main", "major", "manual",
        "marginal", "massive", "maximum", "mechanical", "medical", "medium", "mental", "mere",
        "merry", "middle", "mild", "military", "minimal", "minimum", "minor", "miserable",
        "abnormal", "abrupt", "absurd", "abstract", "accessible", "accidental", "additional", "administrative",
        "adventurous", "affectionate", "aggressive", "alternative", "ambitious", "ample", "ancient", "annual",
        "apparent", "arrogant", "artistic", "ashamed", "asleep", "athletic", "attentive", "awake",
        "bad", "bare", "beneficial", "biological", "bizarre", "black", "blue", "brown",
        "brutal", "childish", "classical", "clinical", "cloudy", "clumsy", "competitive", "conservative",
        "contemporary", "courageous", "criminal", "dead", "decisive", "defensive", "double", "dumb",
        "educational", "electric", "energetic", "environmental", "eventual", "extraordinary", "far", "grey",
        "historical", "hurt", "impossible", "improbable", "incredible", "irregular", "irrelevant", "logical",
        "magnificent", "male", "marvellous", "mature", "messy", "mistaken", "modern", "modest",
        "moist", "mortal", "mysterious", "naive", "naked", "nasty", "neat", "negative",
        "nice", "noble", "noisy", "nuclear", "numerous", "obedient", "occasional", "odd",
        "offensive", "official", "only", "opposite", "optimistic", "ordinary", "organic", "original",
        "other", "outstanding", "overall", "pale", "partial", "particular", "passionate", "passive",
        "perfect", "permanent", "personal", "pessimistic", "physical", "pleasant", "political", "positive",
        "practical", "precious", "precise", "pregnant", "premature", "primary", "principal", "private",
        "probable", "productive", "professional", "profound", "prominent", "proper", "protective", "proud",
        "pure", "purple", "racial", "radical", "rainy", "random", "rapid", "rare",
        "rational", "raw", "realistic", "recent", "reckless", "relative", "religious", "reluctant",
        "remote", "ridiculous", "rigid", "ripe", "risky", "romantic", "rough", "round",
        "royal", "rude", "rural", "same", "satisfactory", "scary", "scientific", "secondary",
        "secure", "selfish", "senior", "sensitive", "separate", "severe", "shallow", "sharp",
        "shiny", "shy", "sick", "significant", "silent", "silly", "single", "skilled",
        "sleepy", "slight", "slim", "smart", "smooth", "social", "solid", "sore",
        "sorry", "sour", "specific", "spicy", "spiritual", "stable", "steady", "steep",
        "stiff", "still", "straight", "strange", "strict", "stupid", "substantial", "subtle",
        "sudden", "sunny", "super", "sure", "suspicious", "swift", "sympathetic", "tasty",
        "technical", "temporary", "tender", "tense", "terrible", "thorough", "tidy", "tight",
        "tiny", "tough", "traditional", "tragic", "transparent", "tremendous", "tricky", "trustworthy",
        "typical", "ugly", "ultimate", "unique", "universal", "urban", "urgent", "usual",
        "vague", "valid", "vast", "vertical", "violent", "virtual", "visible", "visual",
        "vital", "vivid", "vulnerable", "weird", "well", "white", "wild", "willing",
        "wise", "worthwhile", "worthy", "wrong", "yellow", "lone", "elder",
        "red", "wet", "violet", "green", "pink", "golden", "soggy", "salty",
        "bland", "stale", "rotten", "crisp", "blunt", "square", "crooked", "skinny",
        "plump", "chubby", "muscular", "bald", "curly", "wavy", "spiky", "hairy",
        "teenage", "gloomy", "grumpy", "moody", "sociable", "dishonest", "sincere", "disloyal",
        "stingy", "tolerant", "intolerant", "lenient", "diligent", "imaginative", "nosy", "talkative",
        "humorous", "witty", "handsome", "ill", "drowsy", "sober", "mute", "envious",
        "superb", "splendid", "fake", "former", "punctual", "prompt", "gradual", "optional",
        "sufficient", "scarce", "abundant", "sparse", "hollow", "coarse", "sticky", "slippery",
        "greasy", "oily", "dusty", "muddy", "sandy", "rocky", "icy", "snowy",
        "foggy", "windy", "stormy", "chilly", "frosty", "humid", "opaque", "yummy",
        "northern", "southern", "eastern", "western", "upper", "inner", "outer", "front",
        "left", "nearby", "distant", "indoor", "outdoor", "luxurious", "filthy", "impure",
        "sensible", "illogical", "irrational", "sane", "impolite", "outgoing", "inactive", "mighty",
        "obese", "overweight", "even", "circular", "triangular", "rectangular", "horizontal", "diagonal",
        "parallel", "stuck", "lukewarm", "fragrant", "smelly", "stinky", "antique", "immature",
        "eternal", "infrequent", "atypical", "indefinite", "ambiguous", "incorrect", "inaccurate", "incomplete",
        "total", "triple", "multiple", "extra", "inadequate", "insufficient", "giant", "miniature",
        "juicy", "creamy", "crunchy", "chewy", "edible", "inedible", "metallic", "silky",
        "numb", "stubborn", "insensitive", "supportive", "expressive", "inclusive", "indecisive", "progressive",
        "ineffective", "inefficient", "deficient", "gracious", "vicious", "tedious", "fabulous", "regional",
        "agricultural", "surgical", "psychological", "theoretical", "tropical", "ethnic", "historic", "patriotic",
        "compulsory", "mandatory", "voluntary", "imaginary", "legendary", "literary", "relevant", "moderate",
        "fashionable", "vacant", "alike", "due", "concrete", "deliberate", "dissimilar", "contrary",
        "subsequent", "supreme", "insignificant", "trivial", "inaccessible", "inconvenient", "inappropriate", "improper",
        "imperfect", "incapable", "irresponsible", "immoral", "inhuman", "next", "fun", "musical",
        "academic", "mutual", "lush", "portable", "electronic", "digital", "durable", "sturdy",
        "robust", "overnight", "overdue", "newborn", "gay", "seasonal", "bankrupt", "profitable",
        "allergic", "chronic", "immune", "frank", "indirect", "secretive", "assertive", "submissive",
        "disobedient", "rebellious", "stylish", "trendy", "scruffy", "shabby", "glamorous", "nutritious",
        "vegetarian", "itchy", "sustainable", "renewable", "recyclable", "sweaty", "bloody", "bony",
        "fleshy", "wrinkly", "spotty", "bushy", "slender", "cosy", "roomy", "spacious",
        "airy", "stuffy", "rusty", "glossy", "sparkly", "fuzzy", "fluffy", "spongy",
        "woody", "glassy", "waxy", "grainy", "lumpy", "bumpy", "hilly", "knowledgeable",
        "literate", "illiterate", "bilingual", "multilingual", "liberal", "secular", "divine", "sacred",
        "evil", "wicked", "invalid", "festive", "naughty", "bossy", "pushy", "fussy",
        "picky", "choosy", "needy", "clingy", "possessive", "homesick", "chatty", "sarcastic",
        "comical", "hilarious", "theatrical", "poetic", "sentimental", "nostalgic", "dynamic", "online",
        "offline", "mobile", "waterproof", "everyday",
    ).distinct()

    // ------------------------------------------------------------
    // Adjectives taking comparative -er and superlative -est
    // صفات قصيرة قابلة للتفضيل بـ er وest فقط؛ الطويلة بلا تفضيل ملتصق.
    // ------------------------------------------------------------
    // صفات التفضيل بـ er/est فقط، لا الطويلة التي تأخذ more/most.
    private val erEstAdjectives = setOf(
        "big", "small", "happy", "quick", "slow", "fast", "easy", "hard",
        "hot", "cold", "warm", "cool", "new", "old", "young", "long",
        "short", "high", "low", "strong", "weak", "rich", "poor", "clean",
        "dirty", "busy", "free", "ready", "early", "late", "sad", "angry",
        "hungry", "thirsty", "healthy", "wealthy", "lucky", "pretty", "funny", "heavy",
        "light", "dark", "bright", "soft", "loud", "quiet", "polite", "simple",
        "gentle", "large", "great", "near", "deep", "wide", "narrow", "thick",
        "thin", "fat", "tall", "full", "empty", "safe", "brave", "brief",
        "broad", "calm", "cheap", "clear", "clever", "close", "cruel", "cute",
        "damp", "dry", "dull", "fair", "fierce", "fine", "firm", "flat",
        "fond", "fresh", "glad", "grim", "harsh", "kind", "lame", "lean",
        "mad", "mild", "true", "ample", "bare", "black", "blue", "brown",
        "cloudy", "clumsy", "dumb", "grey", "messy", "moist", "nasty", "neat",
        "nice", "noble", "noisy", "odd", "pale", "proud", "pure", "rainy",
        "rare", "raw", "remote", "ripe", "risky", "rough", "round", "rude",
        "scary", "shallow", "sharp", "shiny", "shy", "sick", "silly", "sleepy",
        "slight", "slim", "smart", "smooth", "sore", "sorry", "sour", "spicy",
        "stable", "steady", "steep", "stiff", "straight", "strange", "strict", "stupid",
        "subtle", "sunny", "sure", "swift", "tasty", "tense", "tidy", "tight",
        "tiny", "tough", "tricky", "ugly", "vague", "vast", "weird", "white",
        "wild", "wise", "worthy", "yellow",
        "red", "wet", "green", "pink", "soggy", "salty", "bland", "stale",
        "crisp", "blunt", "square", "skinny", "plump", "chubby", "bald", "curly",
        "wavy", "spiky", "hairy", "gloomy", "grumpy", "moody", "stingy", "nosy",
        "witty", "handsome", "drowsy", "sober", "prompt", "scarce", "sparse", "hollow",
        "coarse", "sticky", "greasy", "oily", "dusty", "muddy", "sandy", "rocky",
        "icy", "snowy", "foggy", "windy", "stormy", "chilly", "frosty", "yummy",
        "filthy", "sane", "mighty", "smelly", "stinky", "juicy", "creamy", "crunchy",
        "chewy", "silky", "lush", "sturdy", "gay", "frank", "trendy", "scruffy",
        "shabby", "itchy", "sweaty", "bloody", "bony", "fleshy", "wrinkly", "spotty",
        "bushy", "slender", "cosy", "roomy", "airy", "stuffy", "rusty", "glossy",
        "sparkly", "fuzzy", "fluffy", "spongy", "woody", "glassy", "waxy", "grainy",
        "lumpy", "bumpy", "hilly", "divine", "evil", "wicked", "naughty", "bossy",
        "pushy", "fussy", "picky", "choosy", "needy", "clingy", "chatty",
    )

    // ------------------------------------------------------------
    // Adjectives taking adverb -ly suffix
    // صفات تقبل لاحقة ly ظرفاً وتُستخدم بها فعلاً.
    // ------------------------------------------------------------
    // صفات تقبل ly ظرفاً وتُستخدم به.
    private val lyAdjectives = setOf(
        "quick", "happy", "slow", "easy", "sad", "angry", "healthy", "lucky",
        "funny", "heavy", "light", "bright", "soft", "loud", "quiet", "polite",
        "simple", "gentle", "true", "whole", "basic", "public", "final", "real",
        "certain", "possible", "important", "different", "similar", "special", "general", "local",
        "national", "natural", "normal", "regular", "popular", "necessary", "dangerous", "serious",
        "obvious", "previous", "various", "famous", "curious", "nervous", "jealous", "conscious",
        "delicious", "anxious", "strong", "weak", "clean", "dirty", "busy", "free",
        "ready", "large", "great", "near", "deep", "wide", "safe", "full",
        "empty", "absolute", "accurate", "active", "actual", "acute", "adequate", "appropriate",
        "approximate", "arbitrary", "artificial", "automatic", "average", "awful", "bitter", "blank",
        "blind", "bold", "brave", "brief", "brilliant", "broad", "calm", "capable",
        "casual", "cautious", "central", "cheap", "civil", "classic", "clear", "clever",
        "close", "collective", "commercial", "common", "complete", "complex", "comprehensive", "confident",
        "consistent", "constant", "continuous", "convenient", "conventional", "correct", "creative", "critical",
        "crucial", "cruel", "cultural", "current", "decent", "definite", "delicate", "democratic",
        "dense", "dependent", "desperate", "difficult", "direct", "distinct", "diverse", "domestic",
        "dominant", "dramatic", "dry", "eager", "economic", "effective", "efficient", "elegant",
        "emotional", "enormous", "enthusiastic", "entire", "equal", "essential", "ethical", "evident",
        "exact", "excellent", "exceptional", "exclusive", "expensive", "explicit", "extensive", "external",
        "extreme", "fair", "false", "familiar", "fantastic", "fatal", "favourite", "fierce",
        "financial", "fine", "firm", "first", "flexible", "fluent", "foolish", "foreign",
        "formal", "fortunate", "frequent", "fresh", "fundamental", "furious", "generous", "genuine",
        "glad", "global", "glorious", "grateful", "greedy", "grim", "guilty", "harsh",
        "honest", "horrible", "huge", "human", "humble", "ideal", "identical", "ignorant",
        "illegal", "immediate", "immense", "impatient", "implicit", "impressive", "abnormal", "abrupt",
        "absurd", "abstract", "accessible", "accidental", "additional", "administrative", "adventurous", "affectionate",
        "aggressive", "alternative", "ambitious", "ample", "annual", "apparent", "arrogant", "artistic",
        "athletic", "attentive", "bad", "beneficial", "biological", "bizarre", "brutal", "childish",
        "classical", "clinical", "clumsy", "competitive", "conservative", "courageous", "criminal", "decisive",
        "defensive", "double", "dumb", "educational", "electric", "energetic", "environmental", "eventual",
        "extraordinary", "historical", "impossible", "improbable", "incredible", "irregular", "irrelevant", "logical",
        "magnificent", "marvellous", "mature", "messy", "mistaken", "modest", "moist", "mortal",
        "mysterious", "naive", "naked", "nasty", "neat", "negative", "nice", "noble",
        "noisy", "numerous", "obedient", "occasional", "odd", "offensive", "official", "optimistic",
        "ordinary", "organic", "original", "outstanding", "pale", "partial", "particular", "passionate",
        "passive", "perfect", "permanent", "personal", "pessimistic", "physical", "pleasant", "political",
        "positive", "practical", "precious", "precise", "premature", "primary", "principal", "private",
        "probable", "productive", "professional", "profound", "prominent", "proper", "protective", "proud",
        "pure", "racial", "radical", "random", "rapid", "rare", "rational", "raw",
        "realistic", "recent", "reckless", "relative", "religious", "reluctant", "remote", "ridiculous",
        "rigid", "ripe", "risky", "romantic", "rough", "round", "royal", "rude",
        "satisfactory", "scary", "scientific", "secondary", "secure", "selfish", "sensitive", "separate",
        "severe", "shallow", "sharp", "shiny", "significant", "silent", "silly", "single",
        "sleepy", "slight", "slim", "smart", "smooth", "social", "solid", "sore",
        "sour", "specific", "spicy", "spiritual", "stable", "steady", "steep", "stiff",
        "strange", "strict", "stupid", "substantial", "subtle", "sudden", "sure", "suspicious",
        "swift", "sympathetic", "tasty", "technical", "temporary", "tender", "tense", "terrible",
        "thorough", "tidy", "tight", "traditional", "tragic", "transparent", "tremendous", "tricky",
        "typical", "ultimate", "unique", "universal", "urgent", "usual", "vague", "valid",
        "vast", "vertical", "violent", "virtual", "visible", "visual", "vital", "vivid",
        "vulnerable", "weird", "wild", "willing", "wise", "worthy", "wrong", "cost",
        "day", "friend", "live", "lone", "love", "curl", "elder",
        "soggy", "bland", "crisp", "blunt", "square", "crooked", "gloomy", "grumpy",
        "moody", "dishonest", "sincere", "disloyal", "stingy", "tolerant", "intolerant", "lenient",
        "diligent", "imaginative", "nosy", "humorous", "witty", "handsome", "drowsy", "sober",
        "mute", "envious", "superb", "splendid", "former", "punctual", "prompt", "gradual",
        "optional", "sufficient", "abundant", "sparse", "hollow", "coarse", "sticky", "icy",
        "chilly", "frosty", "opaque", "distant", "luxurious", "filthy", "impure", "sensible",
        "illogical", "irrational", "sane", "impolite", "inactive", "mighty", "even", "horizontal",
        "diagonal", "fragrant", "immature", "eternal", "infrequent", "atypical", "indefinite", "ambiguous",
        "incorrect", "inaccurate", "incomplete", "total", "inadequate", "insufficient", "numb", "stubborn",
        "insensitive", "supportive", "expressive", "inclusive", "indecisive", "progressive", "ineffective", "inefficient",
        "deficient", "gracious", "vicious", "tedious", "fabulous", "regional", "surgical", "psychological",
        "theoretical", "ethnic", "historic", "patriotic", "compulsory", "voluntary", "relevant", "moderate",
        "fashionable", "vacant", "concrete", "deliberate", "dissimilar", "subsequent", "supreme", "insignificant",
        "trivial", "inconvenient", "inappropriate", "improper", "imperfect", "irresponsible", "immoral", "inhuman",
        "musical", "academic", "mutual", "lush", "electronic", "digital", "sturdy", "robust",
        "seasonal", "profitable", "chronic", "frank", "indirect", "secretive", "assertive", "submissive",
        "disobedient", "rebellious", "stylish", "trendy", "scruffy", "shabby", "glamorous", "nutritious",
        "sustainable", "cosy", "spacious", "airy", "stuffy", "glossy", "fuzzy", "fluffy",
        "glassy", "bumpy", "knowledgeable", "liberal", "divine", "sacred", "evil", "wicked",
        "invalid", "festive", "naughty", "bossy", "pushy", "fussy", "possessive", "chatty",
        "sarcastic", "comical", "hilarious", "theatrical", "poetic", "sentimental", "nostalgic", "dynamic",
    )

    // ------------------------------------------------------------
    // Adjectives taking -ness noun suffix
    // صفات تقبل لاحقة ness مصدراً وتُستخدم بها فعلاً.
    // ------------------------------------------------------------
    // صفات تقبل ness مصدراً وتُستخدم به.
    private val nessAdjectives = setOf(
        "happy", "sad", "kind", "dark", "weak", "ready", "busy", "easy",
        "heavy", "aware", "bitter", "blind", "bold", "calm", "clever", "close",
        "cold", "cool", "correct", "crazy", "cruel", "damp", "deaf", "deep",
        "dense", "dim", "dry", "eager", "empty", "fair", "false", "fat",
        "fierce", "firm", "fit", "flat", "fond", "foolish", "fresh", "full",
        "gentle", "glad", "good", "great", "grim", "guilty", "hard", "harsh",
        "hot", "humble", "hungry", "idle", "keen", "lame", "large", "late",
        "lazy", "lean", "light", "likely", "loud", "low", "mad", "mild",
        "narrow", "nervous", "new", "old", "polite", "poor", "quick", "quiet",
        "real", "rich", "safe", "serious", "simple", "slow", "small", "soft",
        "strong", "thick", "thin", "thirsty", "true", "warm", "wide", "young",
        "absent", "absolute", "accurate", "active", "acute", "adequate", "alert", "appropriate",
        "arbitrary", "awkward", "blank", "brave", "brief", "bright", "broad", "capable",
        "casual", "cautious", "certain", "cheap", "civil", "common", "compact", "complete",
        "complex", "conscious", "constant", "convenient", "creative", "curious", "decent", "definite",
        "delicate", "dependent", "desperate", "different", "difficult", "direct", "dirty", "discrete",
        "distinct", "dizzy", "dramatic", "dull", "effective", "efficient", "elegant", "enormous",
        "equal", "essential", "exact", "excellent", "exclusive", "expensive", "explicit", "external",
        "extreme", "faint", "fancy", "feeble", "fine", "flexible", "fluent", "foreign",
        "fragile", "free", "frequent", "furious", "glorious", "gorgeous", "grateful", "greedy",
        "healthy", "hidden", "high", "holy", "honest", "horrible", "huge", "human",
        "ignorant", "immediate", "immense", "impressive", "abrupt", "abstract", "adventurous", "aggressive",
        "ambitious", "ample", "attentive", "bad", "bare", "black", "blue", "brown",
        "childish", "cloudy", "clumsy", "competitive", "dead", "decisive", "dumb", "grey",
        "male", "messy", "moist", "mysterious", "naive", "naked", "nasty", "neat",
        "nice", "noble", "noisy", "numerous", "odd", "offensive", "ordinary", "pale",
        "passive", "perfect", "pleasant", "precious", "precise", "productive", "profound", "proud",
        "pure", "purple", "rainy", "random", "rapid", "rare", "raw", "reckless",
        "religious", "remote", "ridiculous", "rigid", "ripe", "risky", "rough", "round",
        "rude", "same", "scary", "selfish", "sensitive", "separate", "severe", "shallow",
        "sharp", "shiny", "sick", "silent", "silly", "single", "sleepy", "slight",
        "slim", "smart", "smooth", "solid", "sore", "sorry", "sour", "spicy",
        "steady", "steep", "stiff", "still", "straight", "strange", "strict", "stupid",
        "subtle", "sudden", "sunny", "sure", "suspicious", "swift", "tasty", "temporary",
        "tender", "tense", "thorough", "tidy", "tight", "tiny", "tough", "tremendous",
        "tricky", "trustworthy", "ugly", "unique", "usual", "vague", "vast", "vivid",
        "vulnerable", "weird", "well", "white", "wild", "willing", "wise", "worthy",
        "wrong", "yellow",
        "red", "wet", "green", "pink", "soggy", "salty", "bland", "stale",
        "rotten", "crisp", "blunt", "square", "crooked", "skinny", "plump", "chubby",
        "bald", "curly", "wavy", "spiky", "hairy", "gloomy", "grumpy", "moody",
        "stingy", "nosy", "talkative", "witty", "handsome", "ill", "drowsy", "sober",
        "mute", "envious", "prompt", "gradual", "scarce", "sparse", "hollow", "coarse",
        "sticky", "slippery", "greasy", "oily", "dusty", "muddy", "sandy", "rocky",
        "icy", "foggy", "windy", "stormy", "chilly", "frosty", "opaque", "yummy",
        "luxurious", "filthy", "sensible", "sane", "impolite", "mighty", "even", "smelly",
        "stinky", "indefinite", "ambiguous", "incorrect", "incomplete", "juicy", "creamy", "crunchy",
        "chewy", "silky", "numb", "stubborn", "supportive", "expressive", "inclusive", "indecisive",
        "ineffective", "gracious", "vicious", "tedious", "fabulous", "moderate", "concrete", "deliberate",
        "inappropriate", "imperfect", "lush", "sturdy", "robust", "gay", "frank", "indirect",
        "secretive", "assertive", "submissive", "rebellious", "stylish", "trendy", "scruffy", "shabby",
        "nutritious", "itchy", "sweaty", "bloody", "bony", "fleshy", "wrinkly", "spotty",
        "bushy", "slender", "cosy", "roomy", "spacious", "airy", "stuffy", "rusty",
        "glossy", "sparkly", "fuzzy", "fluffy", "spongy", "woody", "glassy", "waxy",
        "grainy", "lumpy", "bumpy", "hilly", "divine", "sacred", "evil", "wicked",
        "festive", "naughty", "bossy", "pushy", "fussy", "picky", "choosy", "needy",
        "clingy", "possessive", "homesick", "chatty", "hilarious",
    )

    // ------------------------------------------------------------
    // Adjectives taking un- negative prefix
    // صفات تقبل سابقة النفي un وتُستخدم بها فعلاً.
    // ------------------------------------------------------------
    // صفات تقبل un النفي وتُستخدم بها.
    private val unAdjectives = setOf(
        "happy", "able", "aware", "certain", "clear", "common", "conscious", "fair",
        "fit", "fortunate", "healthy", "important", "kind", "known", "likely", "lucky",
        "natural", "necessary", "popular", "ready", "real", "safe", "true", "welcome",
        "afraid", "attractive", "broken", "clean", "conventional", "cooperative", "equal", "familiar",
        "grateful", "just", "adventurous", "aggressive", "ambitious", "ashamed", "beneficial", "competitive",
        "conservative", "official", "original", "pleasant", "productive", "professional", "realistic", "religious",
        "ripe", "romantic", "satisfactory", "scientific", "selfish", "skilled", "social", "stable",
        "steady", "sure", "sympathetic", "tidy", "trustworthy", "usual", "willing", "wise",
        "worthy",
        "sociable", "imaginative", "even", "stuck", "ambiguous", "supportive", "gracious", "patriotic",
        "fashionable", "musical", "academic", "seasonal", "profitable", "assertive", "sustainable", "fussy",
        "poetic", "sentimental",
    )

    // ------------------------------------------------------------
    // SECTION 4: SPELLING HELPERS — consonant doubling bases
    // قسم مساعدات الإملاء: أصول تضاعف حرفها الأخير قبل ing وed وer وest حيث يصح.
    // ------------------------------------------------------------
    private val doublingBases = setOf(
        "run", "swim", "stop", "plan", "sit", "get", "put", "cut",
        "big", "hot", "sad", "fat", "thin", "wet", "red", "begin", "forget", "prefer",
        "admit", "control", "permit", "occur", "regret", "equip", "grab", "drop",
        "shop", "chat", "rob", "hug", "nod", "pat", "rub", "slip",
        "step", "trip", "wrap", "drag", "pinch", "plot", "plug", "spot",
        "stir", "strap", "tap", "tip", "trap", "trot", "tug", "slim",
        "wed", "grin", "sin", "drug", "top", "star", "skin", "bag",
        "map", "pen", "ship", "bus", "gas", "kid", "program", 
        "shut", "quit", "bet", "dig", "allot", "bar", "bat", "bid",
        "blog", "blot", "cap", "chip", "clip", "compel", "dip", "emit",
        "forbid", "grip", "hum", "jam", "knit", "log", "nap", "omit",
        "pet", "pin", "pop", "rebel", "refer", "scan", "shed", "shrug",
        "sip", "skip", "slap", "snap", "spin", "spit", "split", "submit",
        "tag", "trim", "upset", "zigzag", "babysit", "fulfil",
    )

    // ------------------------------------------------------------
    // Helper: consonant + y ending check
    // مساعدة إملائية: هل تنتهي الكلمة بحرف ساكن ثم y، فتتحول y إلى i.
    // ------------------------------------------------------------
    private fun endsConsonantY(word: String): Boolean =
        word.length >= 2 && word.endsWith('y') && word[word.length - 2] !in "aeiou"

    // ------------------------------------------------------------
    // Helper: double the final consonant
    // مساعدة إملائية: مضاعفة الحرف الأخير للأصول المعينة فقط.
    // ------------------------------------------------------------
    private fun doubled(word: String): String =
        if (word in doublingBases && word.last() !in "aeiouwxy") word + word.last() else word

    // ------------------------------------------------------------
    // SECTION 5: MORPHOLOGY FUNCTIONS
    // قسم الدوال الصرفية: كل دالة تولّد صيغة ملتصقة كلمة واحدة، واسمها الإنجليزي معبّر ووصفها بالعربية.
    // ------------------------------------------------------------
    // ------------------------------------------------------------
    // Function: englishPluralSForm — plural s/es/ies
    // دالة جمع الأسماء المعدودة.
    // ------------------------------------------------------------
    /** دالة الجمع بـ s وes وies: city تصير cities وbox تصير boxes. */
    fun englishPluralSForm(noun: String): String = addEnglishS(noun)

    // ------------------------------------------------------------
    // Function: englishThirdPersonSForm — third-person s/es/ies
    // دالة صيغة الغائب للأفعال.
    // ------------------------------------------------------------
    /** دالة الغائب بـ s وes وies: study تصير studies وwatch تصير watches. */
    fun englishThirdPersonSForm(verb: String): String = when (verb) {
        "have" -> "has"
        "be" -> "is"
        "do" -> "does"
        "go" -> "goes"
        else -> addEnglishS(verb)
    }

    // ------------------------------------------------------------
    // Helper: addEnglishS — shared s/es/ies spelling
    // مساعدة إملائية مشتركة لإضافة s وes وies وتحويل f/fe إلى ves حيث يصح.
    // ------------------------------------------------------------
    private fun addEnglishS(word: String): String = when {
        endsConsonantY(word) -> word.dropLast(1) + "ies"
        word.endsWith("s") || word.endsWith("x") || word.endsWith("z") ||
            word.endsWith("ch") || word.endsWith("sh") -> word + "es"
        word in setOf("hero", "tomato", "potato", "echo", "volcano", "veto", "mosquito") -> word + "es"
        word.endsWith("fe") -> word.dropLast(2) + "ves"
        word in setOf("life", "wife", "knife", "leaf", "wolf") ->
            if (word.endsWith("fe")) word.dropLast(2) + "ves" else word.dropLast(1) + "ves"
        else -> word + "s"
    }

    // ------------------------------------------------------------
    // Function: englishIngForm — -ing form
    // دالة صيغة ing مع حذف e ومضاعفة الحرف حيث يصح.
    // ------------------------------------------------------------
    /** دالة ing مع حذف e ومضاعفة الحرف: write تصير writing وrun تصير running وbe تصير being. */
    fun englishIngForm(verb: String): String = when {
        verb == "be" -> "being"
        verb == "dye" -> "dyeing"
        verb.endsWith("ie") -> verb.dropLast(2) + "ying"
        verb.endsWith("c") -> verb + "king"
        verb.endsWith("e") && !verb.endsWith("ee") && !verb.endsWith("ye") &&
            !verb.endsWith("oe") && verb.length > 2 -> verb.dropLast(1) + "ing"
        else -> doubled(verb) + "ing"
    }

    // ------------------------------------------------------------
    // Function: englishRegularPastEdForm — regular past -ed
    // دالة الماضي المنتظم؛ المنتهية بـ e تأخذ d فقط، وغير المنتظمة لا تدخلها.
    // ------------------------------------------------------------
    /** دالة الماضي المنتظم بـ ed: walk تصير walked وstudy تصير studied وstop تصير stopped. */
    fun englishRegularPastEdForm(verb: String): String = when {
        verb.endsWith("c") -> verb + "ked"
        endsConsonantY(verb) -> verb.dropLast(1) + "ied"
        verb.endsWith("e") -> verb + "d"
        else -> doubled(verb) + "ed"
    }

    // ------------------------------------------------------------
    // Function: englishComparativeErForm — comparative -er
    // دالة التفضيل للصفات القصيرة المعينة فقط.
    // ------------------------------------------------------------
    /** دالة التفضيل بـ er للصفات المعينة: big تصير bigger وhappy تصير happier. */
    fun englishComparativeErForm(adjective: String): String = when {
        endsConsonantY(adjective) -> adjective.dropLast(1) + "ier"
        adjective.endsWith("e") -> adjective + "r"
        else -> doubled(adjective) + "er"
    }

    // ------------------------------------------------------------
    // Function: englishSuperlativeEstForm — superlative -est
    // دالة الأعلى للصفات القصيرة المعينة فقط.
    // ------------------------------------------------------------
    /** دالة الأعلى بـ est للصفات المعينة: big تصير biggest وhappy تصير happiest. */
    fun englishSuperlativeEstForm(adjective: String): String = when {
        endsConsonantY(adjective) -> adjective.dropLast(1) + "iest"
        adjective.endsWith("e") -> adjective + "st"
        else -> doubled(adjective) + "est"
    }

    // ------------------------------------------------------------
    // Function: englishAdverbLyForm — adverb -ly
    // دالة الظرف بلاحقة ly للصفات المعينة.
    // ------------------------------------------------------------
    /** دالة الظرف بـ ly: quick تصير quickly وhappy تصير happily وgentle تصير gently. */
    fun englishAdverbLyForm(adjective: String): String = when (adjective) {
        "true" -> "truly"
        "whole" -> "wholly"
        "full" -> "fully"
        "public" -> "publicly"
        "day" -> "daily"
        else -> when {
            endsConsonantY(adjective) -> adjective.dropLast(1) + "ily"
            adjective.endsWith("le") && adjective.length > 2 &&
                adjective[adjective.length - 3] !in "aeiou" -> adjective.dropLast(1) + "y"
            adjective.endsWith("ic") -> adjective + "ally"
            else -> adjective + "ly"
        }
    }

    // ------------------------------------------------------------
    // Function: englishPossessiveApostropheSForm — possessive 's
    // دالة الملكية الملتصقة للأسماء المعدودة.
    // ------------------------------------------------------------
    /** دالة الملكية بـ 's ملتصقة: book تصير book's وcity تصير city's. */
    fun englishPossessiveApostropheSForm(noun: String): String = noun + "'s"

    // ------------------------------------------------------------
    // Function: englishUnPrefixForm — un- negative prefix
    // دالة النفي بسابقة un للصفات المعينة.
    // ------------------------------------------------------------
    /** دالة النفي بـ un ملتصقة: happy تصير unhappy. */
    fun englishUnPrefixForm(adjective: String): String = "un" + adjective

    // ------------------------------------------------------------
    // Function: englishRePrefixForm — re- prefix
    // دالة الإعادة بسابقة re للأفعال المعينة.
    // ------------------------------------------------------------
    /** دالة الإعادة بـ re ملتصقة: write تصير rewrite. */
    fun englishRePrefixForm(verb: String): String = "re" + verb

    // ------------------------------------------------------------
    // Function: englishNessNounForm — -ness noun
    // دالة المصدر بلاحقة ness للصفات المعينة.
    // ------------------------------------------------------------
    /** دالة المصدر بـ ness: happy تصير happiness. */
    fun englishNessNounForm(adjective: String): String =
        if (endsConsonantY(adjective)) adjective.dropLast(1) + "iness" else adjective + "ness"

    // ------------------------------------------------------------
    // Function: englishAgentErNounForm — agent -er noun
    // دالة اسم الفاعل بلاحقة er للأفعال المعينة.
    // ------------------------------------------------------------
    /** دالة اسم الفاعل بـ er: teach تصير teacher وrun تصير runner. */
    fun englishAgentErNounForm(verb: String): String = when {
        endsConsonantY(verb) -> verb.dropLast(1) + "ier"
        verb.endsWith("e") && !verb.endsWith("ee") -> verb + "r"
        else -> doubled(verb) + "er"
    }

    // ------------------------------------------------------------
    // Function: englishFulAdjectiveForm — -ful adjective
    // دالة الصفة بلاحقة ful للأسماء المعينة.
    // ------------------------------------------------------------
    /** دالة الصفة بـ ful: beauty تصير beautiful وhope تصير hopeful. */
    fun englishFulAdjectiveForm(noun: String): String =
        if (endsConsonantY(noun)) noun.dropLast(1) + "iful" else noun + "ful"

    // ------------------------------------------------------------
    // Function: englishLessAdjectiveForm — -less adjective
    // دالة الصفة بلاحقة less للأسماء المعينة.
    // ------------------------------------------------------------
    /** دالة الصفة بـ less: hope تصير hopeless. */
    fun englishLessAdjectiveForm(noun: String): String = noun + "less"

    // ------------------------------------------------------------
    // Function: englishAbleAdjectiveForm — -able adjective
    // دالة القابلية بلاحقة able للأفعال المعينة.
    // ------------------------------------------------------------
    /** دالة القابلية بـ able: read تصير readable وrely تصير reliable. */
    fun englishAbleAdjectiveForm(verb: String): String = when (verb) {
        "change" -> "changeable"
        "manage" -> "manageable"
        "replace" -> "replaceable"
        "control" -> "controllable"
        else -> when {
        endsConsonantY(verb) -> verb.dropLast(1) + "iable"
        verb.endsWith("e") && verb !in setOf("see", "agree", "be") ->
            verb.dropLast(1) + "able"
        else -> verb + "able"
        }
    }

    // ------------------------------------------------------------
    // Function: englishFormsOf — all forms of one word
    // كل صيغ كلمة واحدة بدوالها المناسبة، للفحص والعرض.
    // ------------------------------------------------------------
    /** كل صيغ كلمة واحدة بدوالها المناسبة، للفحص والعرض. */
    fun englishFormsOf(word: String): List<Pair<String, String>> {
        val forms = mutableListOf<Pair<String, String>>()
        if (word in verbs) {
            forms += "englishThirdPersonSForm" to englishThirdPersonSForm(word)
            forms += "englishIngForm" to englishIngForm(word)
            if (word in regularVerbs) {
                forms += "englishRegularPastEdForm" to englishRegularPastEdForm(word)
            }
            if (word in reVerbs) forms += "englishRePrefixForm" to englishRePrefixForm(word)
            if (word in ableVerbs) {
                forms += "englishAbleAdjectiveForm" to englishAbleAdjectiveForm(word)
            }
            if (word in agentErVerbs) {
                forms += "englishAgentErNounForm" to englishAgentErNounForm(word)
            }
        }
        if (word in countableNouns) {
            forms += "englishPluralSForm" to englishPluralSForm(word)
            forms += "englishPossessiveApostropheSForm" to
                englishPossessiveApostropheSForm(word)
        }
        if (word in fulNouns) forms += "englishFulAdjectiveForm" to englishFulAdjectiveForm(word)
        if (word in lessNouns) {
            forms += "englishLessAdjectiveForm" to englishLessAdjectiveForm(word)
        }
        if (word in erEstAdjectives) {
            forms += "englishComparativeErForm" to englishComparativeErForm(word)
            forms += "englishSuperlativeEstForm" to englishSuperlativeEstForm(word)
        }
        if (word in lyAdjectives) {
            forms += "englishAdverbLyForm" to englishAdverbLyForm(word)
        }
        if (word in nessAdjectives) {
            forms += "englishNessNounForm" to englishNessNounForm(word)
        }
        if (word in unAdjectives) {
            forms += "englishUnPrefixForm" to englishUnPrefixForm(word)
        }
        return forms.distinctBy { it.second }
    }

    // ------------------------------------------------------------
    // Function: englishFirstClassifiedWords — first classified words
    // أول الكلمات المصنفة بترتيب أقسامها، للعرض.
    // ------------------------------------------------------------
    /** أول الكلمات المصنفة بترتيب أقسامها، للعرض على المستخدم. */
    fun englishFirstClassifiedWords(count: Int): List<String> =
        (verbs + countableNouns + plainNouns + gradableAdjectives).distinct().take(count)

    // ------------------------------------------------------------
    // Function: englishClassifiedWordCount — classified word count
    // عدد الكلمات المصنفة المتميزة في كل الأقسام.
    // ------------------------------------------------------------
    fun englishClassifiedWordCount(): Int =
        (verbs + countableNouns + plainNouns + gradableAdjectives + fulNouns + lessNouns +
            nessAdjectives + unAdjectives).distinct().size

    // ------------------------------------------------------------
    // All generated forms cache
    // كل الصيغ المولدة من كل الأصول، بلا تكرار، لبحث الاقتراحات.
    // ------------------------------------------------------------
    private val allForms: List<String> by lazy {
        (verbs + countableNouns + plainNouns + gradableAdjectives + fulNouns + lessNouns +
            nessAdjectives + unAdjectives).distinct()
            .flatMap { word -> englishFormsOf(word).map { it.second } }
            .distinct()
    }

    // ------------------------------------------------------------
    // SECTION 6: SUGGESTION CANDIDATES — englishMorphologyCandidates
    // قسم مرشحات الاقتراحات: سبع صيغ كحد أقصى يعيّنه المستدعي، وقاعدة 30% مطبقة هنا.
    // ------------------------------------------------------------
    /**
     * مرشحات الدوال لما كتبه المستخدم: صيغ ملتصقة كلمة واحدة تبدأ بالمكتوب،
     * وقاعدة 30% مطبقة هنا فلا تُقترح صيغة كتب أقل من 30% منها.
     */
    fun englishMorphologyCandidates(prefix: String, limit: Int): List<String> {
        val typed = prefix.lowercase()
        if (typed.isEmpty() || limit <= 0) return emptyList()
        return allForms.asSequence()
            .filter { it.startsWith(typed) && it != typed }
            .filter { typed.length * 10 >= it.length * 3 }
            .take(limit)
            .toList()
    }
}
