package com.yaman.keyboard.ime

/**
 * دوال اللغة الإنجليزية الصرفية: كل صيغة كلمة واحدة ملتصقة، لا صيغ من
 * كلمتين منفصلتين. الكلمات مصنفة فرزاً صحيحاً، وكل كلمة في دوالها
 * المناسبة التي تقبلها وتُستخدم فيها فعلاً فقط: الأفعال المنتظمة وحدها
 * لماضي ed، والأسماء المعدودة وحدها للجمع والملكية، والصفات القصيرة
 * القابلة للتفضيل وحدها لـ er/est، وأدوات التعريف والتنكير كلمات عادية
 * لا دوال لها.
 */
internal object EnglishMorphology {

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
        "entertain", "excite", "expand",
    ).distinct()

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
        "depend", "compare", "fail", "avoid", "manage", "encourage", "admit", "hide",
        "belong", "repair", "improve", "release", "refuse", "handle", "invite", "repeat",
        "examine", "survive", "escape", "pretend", "connect", "warn", "prefer", "discover",
        "complain", "divide", "rely", "apply", "identify", "achieve", "act", "adapt",
        "address", "admire", "adopt", "advance", "advise", "afford", "aim", "alarm",
        "alert", "apologize", "appeal", "appoint", "appreciate", "approach", "approve", "arrange",
        "arrest", "assign", "assist", "assume", "attach", "attempt", "attend", "attract",
        "bake", "balance", "ban", "base", "beg", "behave", "blame", "bless",
        "blind", "block", "boil", "borrow", "bother", "bounce", "bow", "branch",
        "breathe", "brush", "bury", "calculate", "calm", "camp", "cancel", "care",
        "celebrate", "challenge", "charge", "chase", "cheat", "chew", "chop", "clap",
        "clean", "clear", "climb", "comb", "command", "comment", "commit", "communicate",
        "compete", "complete", "concentrate", "concern", "conclude", "conduct", "consist", "contain",
        "cook", "copy", "correct", "count", "crack", "crash", "crush", "cure",
        "debate", "decay", "decorate", "delay", "demand", "deny", "design", "destroy",
        "detect", "dial", "disappear", "disappoint", "discuss", "dismiss", "display", "drag",
        "drain", "dress", "elect", "farm", "form", "gain", "hunt", "install",
        "invent", "measure", "name", "own", "paint", "predict", "prevent", "print",
        "respect", "suit", "touch", "train", "turn", "unite", "view", "wink",
        "wipe", "wrestle", "yawn", "zip", "zoom", "drift", "drill", "drip",
        "drown", "earn", "edit", "educate", "embarrass", "employ", "enable", "engage",
        "enhance", "ensure", "entertain", "excite", "expand",
    )

    // أفعال تقبل re الإعادة وتُستخدم بها.
    private val reVerbs = setOf(
        "write", "read", "build", "do", "make", "take", "use", "play",
        "open", "start", "check", "consider", "enter", "join", "name", "place",
        "print", "sell", "send", "set", "think", "turn", "visit", "cover",
        "create", "design", "elect", "form", "gain", "install", "invent", "pay",
        "produce", "record", "tell", "try", "unite", "view", "arrange", "attach",
        "connect", "decorate", "discover", "examine", "paint", "tie", "train",
    )

    // أفعال تقبل able القابلية وتُستخدم بها.
    private val ableVerbs = setOf(
        "read", "write", "use", "love", "move", "accept", "avoid", "believe",
        "change", "compare", "consider", "control", "count", "depend", "desire", "enjoy",
        "favour", "forget", "notice", "predict", "prefer", "prevent", "recognize", "rely",
        "remark", "remove", "replace", "respect", "understand", "value", "wash", "wear",
        "work", "manage", "measure", "reason", "suit", "touch", "achieve", "adapt",
        "admire", "admit", "adopt", "advance", "advise", "afford", "arrange", "assign",
        "attach", "attempt", "attend", "bake", "blame", "break", "breathe", "catch",
        "charge", "check", "choose", "clean", "clear", "climb", "collect", "complete",
        "confirm", "connect", "contain", "cook", "copy", "correct", "cure", "damage",
        "dance", "decide", "deliver", "describe", "destroy", "detect", "develop", "discover",
        "discuss", "drag", "drive", "escape", "examine", "explain", "find", "finish",
        "fix", "form", "hide", "hunt", "identify", "imagine", "improve", "install",
        "invent", "join", "kill", "know", "learn", "like", "mention", "name",
    )

    // أفعال اسم فاعلها بـ er ويُستخدم.
    private val agentErVerbs = setOf(
        "teach", "write", "drive", "dance", "run", "swim", "read", "learn",
        "speak", "listen", "talk", "call", "help", "work", "play", "sing",
        "build", "lead", "manage", "own", "paint", "print", "report", "sell",
        "send", "serve", "support", "travel", "visit", "wait", "win", "buy",
        "catch", "clean", "cook", "draw", "farm", "fight", "follow", "hunt",
        "keep", "kill", "make", "produce", "protect", "publish", "record", "repair",
        "save", "search", "show", "start", "stop", "take", "think", "train",
        "use", "watch", "wear", "wonder", "bake", "camp", "carry", "climb",
        "copy", "design", "develop", "discover", "dress", "examine", "perform", "spend",
        "walk", "wash",
    )

    // ===== قسم الأسماء المعدودة =====
    // للجمع والملكية فقط؛ غير المعدود وغير المنتظم الجمع خارجها.
    private val countableNouns = listOf(
        "watch", "word", "name", "place", "friend", "train", "shop", "store",
        "mother", "father", "life", "question", "answer", "point", "right", "study",
        "job", "kind", "head", "end", "law", "face", "change", "reason",
        "force", "park", "address", "alarm", "attempt", "average", "base", "block",
        "bone", "brain", "branch", "breath", "brush", "call", "camp", "catch",
        "cause", "charge", "chemical", "chief", "claim", "cloud", "colour", "command",
        "comment", "control", "cook", "copy", "cost", "count", "cover", "crack",
        "crash", "cross", "cure", "current", "date", "deal", "debate", "debt",
        "delay", "demand", "design", "desire", "doubt", "dress", "drive", "drop",
        "duty", "effort", "error", "event", "exchange", "excuse", "exercise", "expert",
        "expression", "faith", "fall", "farm", "fault", "favour", "fear", "feature",
        "female", "fight", "file", "film", "fire", "firm", "fish", "flash",
        "flavour", "flood", "flow", "fold", "form", "fruit", "future", "gain",
        "gaze", "glance", "grace", "grin", "guard", "guess", "guide", "hair",
        "hand", "handle", "harm", "hat", "hate", "heart", "heat", "help",
        "hit", "home", "hunt", "hurry", "increase", "influence", "interest", "iron",
        "joint", "joke", "joy", "judge", "jump", "junior", "kick", "kiss",
        "knock", "label", "laugh", "lie", "lift", "light", "limit", "link",
        "liquid", "load", "lock", "look", "magic", "march", "mark", "match",
        "matter", "maximum", "meaning", "measure", "medium", "mention", "mercy", "middle",
        "milk", "mind", "minimum", "miss", "model", "moral", "mouth", "native",
        "note", "notice", "offer", "order", "pack", "pain", "paint", "paper",
        "part", "patient", "pause", "peace", "phone", "pick", "plain", "plan",
        "plant", "play", "plot", "potential", "present", "press", "price", "print",
        "promise", "purpose", "race", "rain", "record", "regard", "register", "regret",
        "release", "remark", "rent", "repair", "reply", "report", "representative", "request",
        "rescue", "resident", "respect", "rest", "return", "review", "reward", "rise",
        "risk", "rock", "roll", "rub", "rule", "run", "rush", "sack",
        "sail", "scratch", "search", "seat", "secret", "sense", "set", "shake",
        "shame", "share", "shelter", "shock", "shout", "show", "sigh", "sign",
        "signal", "sin", "sink", "ski", "skill", "sleep", "slip", "smile",
        "smoke", "snow", "sorrow", "sort", "sound", "speech", "spell", "spill",
        "spoon", "spot", "squeeze", "standard", "stare", "start", "stay", "step",
        "stick", "stop", "stress", "stretch", "strike", "strip", "stroke", "struggle",
        "stuff", "success", "suit", "supply", "support", "surprise", "suspect", "swallow",
        "sweat", "sweet", "swim", "switch", "talk", "tap", "taste", "test",
        "thought", "throw", "tip", "tire", "touch", "tour", "trade", "transport",
        "trap", "trick", "trip", "trouble", "trust", "truth", "try", "turn",
        "twist", "type", "uniform", "update", "use", "value", "view", "visit",
        "voice", "vote", "wait", "wake", "walk", "wander", "wash", "waste",
        "water", "wave", "wear", "weight", "welcome", "whisper", "whistle", "wire",
        "wish", "wonder", "work", "worry", "worth", "wrap", "wreck", "yell",
        "youth", "accident", "account", "activity", "actor", "actress", "adult", "adventure",
        "affair", "afternoon", "age", "agent", "agreement", "album", "amount", "angle",
        "ankle", "anniversary", "apartment", "application", "appointment", "arm", "army", "arrangement",
        "arrow", "article", "artist", "aspect", "assistant", "athlete", "attitude", "audience",
        "author", "autumn",
        "journey",
    ).distinct()

    // أسماء تقبل ful وless أو أحدهما وتُستخدم به.
    private val fulNouns = setOf(
        "beauty", "hope", "care", "help", "use", "wonder", "power", "thank",
        "pain", "peace", "joy", "play", "skill", "success", "thought", "truth",
        "waste", "mercy", "pity", "plenty", "duty", "harm", "meaning", "purpose",
        "respect", "shame", "taste", "trust", "cheer", "delight", "doubt", "event",
        "faith", "fear", "force", "grace", "hand", "mouth", "need", "rest",
        "spoon", "stress", "watch", "youth", "bliss", "boast", "colour", "disgrace",
        "dread", "fruit", "hate", "sorrow",
    )
    private val lessNouns = setOf(
        "hope", "care", "help", "use", "power", "pain", "home", "job",
        "meaning", "purpose", "shame", "taste", "thought", "value", "weight", "wire",
        "worth", "end", "fear", "harm", "heart", "land", "life", "limit",
        "mind", "name", "need", "point", "rest", "sense", "sleep", "speech",
        "spot", "time", "word", "effort", "error", "fault", "flaw", "hair",
        "hat", "law", "mother", "father", "child", "friend", "sleeve", "tooth",
        "air", "art", "blood", "bone", "brain", "breath", "cloud", "colour",
        "comfort", "cost", "date", "defence", "doubt", "expression", "faith", "feature",
        "flavour", "form", "fruit", "head", "paper", "price", "voice",
    )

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
        "dangerous", "famous", "serious", "careful", "useful", "beautiful", "important", "different",
        "similar", "special", "general", "local", "national", "natural", "normal", "regular",
        "popular", "necessary", "available", "responsible", "comfortable", "obvious", "previous", "various",
        "curious", "nervous", "jealous", "conscious", "delicious", "anxious", "certain", "possible",
        "whole", "basic", "public", "final", "real", "able", "likely", "welcome",
        "aware", "afraid", "alive", "alone", "absent", "absolute", "acceptable", "accurate",
        "active", "actual", "acute", "adequate", "alert", "appropriate", "approximate", "arbitrary",
        "artificial", "attractive", "automatic", "average", "awful", "awkward", "bitter", "blank",
        "blind", "bold", "brave", "brief", "brilliant", "broad", "broken", "calm",
        "capable", "casual", "cautious", "central", "cheap", "cheerful", "chemical", "chief",
        "civil", "classic", "clear", "clever", "close", "collective", "commercial", "common",
        "compact", "complete", "complex", "comprehensive", "confident", "consistent", "constant", "content",
        "continuous", "convenient", "conventional", "cooperative", "correct", "costly", "crazy", "creative",
        "critical", "crucial", "cruel", "cultural", "current", "cute", "daily", "damp",
        "deaf", "decent", "definite", "delicate", "democratic", "dense", "dependent", "desirable",
        "desperate", "detailed", "determined", "difficult", "dim", "direct", "disabled", "disciplined",
        "discrete", "distinct", "diverse", "dizzy", "domestic", "dominant", "doubtful", "dramatic",
        "dry", "dull", "eager", "economic", "effective", "efficient", "elastic", "elegant",
        "emotional", "enormous", "enthusiastic", "entire", "equal", "essential", "ethical", "evident",
        "exact", "excellent", "exceptional", "excited", "exciting", "exclusive", "expensive", "expert",
        "explicit", "extensive", "external", "extreme", "faint", "fair", "faithful", "false",
        "familiar", "fancy", "fantastic", "fashionable", "fatal", "favourite", "fearful", "feeble",
        "female", "fierce", "financial", "fine", "firm", "first", "fit", "fixed",
        "flat", "flexible", "fluent", "fond", "foolish", "foreign", "formal", "fortunate",
        "fragile", "frequent", "fresh", "friendly", "frightened", "frightening", "frozen", "fruitful",
        "fundamental", "furious", "future", "generous", "genuine", "glad", "global", "glorious",
        "gorgeous", "grateful", "greedy", "grim", "guilty", "harmless", "harsh", "helpful",
        "helpless", "hidden", "holy", "honest", "hopeful", "hopeless", "horrible", "huge",
        "human", "humble", "ideal", "identical", "idle", "ignorant", "illegal", "immediate",
        "immense", "impatient", "implicit", "impressive", "independent", "individual", "industrial", "inevitable",
        "informal", "inherent", "initial", "innocent", "innovative", "insane", "insecure", "instant",
        "intellectual", "intelligent", "intense", "intensive", "interested", "interesting", "internal", "international",
        "intimate", "invisible", "ironic", "isolated", "joint", "junior", "just", "keen",
        "kind", "known", "lame", "last", "lawful", "lazy", "leading", "lean",
        "legal", "legitimate", "limited", "liquid", "little", "lively", "lonely", "loose",
        "lovely", "loyal", "mad", "magic", "main", "major", "manual", "marginal",
        "marked", "married", "massive", "maximum", "meaningful", "mechanical", "medical", "medium",
        "mental", "mere", "merry", "middle", "mild", "military", "minimal", "minimum",
        "minor", "miserable",
    ).distinct()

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
        "mad", "mild", "true",
    )

    // صفات تقبل ly ظرفاً وتُستخدم به.
    private val lyAdjectives = setOf(
        "quick", "happy", "slow", "easy", "sad", "angry", "healthy", "lucky",
        "funny", "heavy", "light", "bright", "soft", "loud", "quiet", "polite",
        "simple", "gentle", "true", "whole", "basic", "public", "final", "real",
        "certain", "possible", "beautiful", "careful", "useful", "important", "different", "similar",
        "special", "general", "local", "national", "natural", "normal", "regular", "popular",
        "necessary", "available", "comfortable", "dangerous", "serious", "obvious", "previous", "various",
        "famous", "curious", "nervous", "jealous", "conscious", "delicious", "anxious", "strong",
        "weak", "clean", "dirty", "busy", "free", "ready", "large", "great",
        "near", "deep", "wide", "safe", "full", "empty", "absolute", "accurate",
        "active", "actual", "acute", "adequate", "appropriate", "approximate", "arbitrary", "artificial",
        "automatic", "average", "awful", "bitter", "blank", "blind", "bold", "brave",
        "brief", "brilliant", "broad", "calm", "capable", "casual", "cautious", "central",
        "cheap", "cheerful", "civil", "classic", "clear", "clever", "close", "collective",
        "commercial", "common", "complete", "complex", "comprehensive", "confident", "consistent", "constant",
        "continuous", "convenient", "conventional", "correct", "creative", "critical", "crucial", "cruel",
        "cultural", "current", "decent", "definite", "delicate", "democratic", "dense", "dependent",
        "desperate", "detailed", "determined", "difficult", "direct", "distinct", "diverse", "domestic",
        "dominant", "dramatic", "dry", "eager", "economic", "effective", "efficient", "elegant",
        "emotional", "enormous", "enthusiastic", "entire", "equal", "essential", "ethical", "evident",
        "exact", "excellent", "exceptional", "exciting", "exclusive", "expensive", "explicit", "extensive",
        "external", "extreme", "fair", "faithful", "false", "familiar", "fantastic", "fashionable",
        "fatal", "favourite", "fearful", "fierce", "financial", "fine", "firm", "first",
        "flexible", "fluent", "foolish", "foreign", "formal", "fortunate", "frequent", "fresh",
        "frightening", "frozen", "fundamental", "furious", "generous", "genuine", "glad", "global",
        "glorious", "grateful", "greedy", "grim", "guilty", "harmless", "harsh", "helpful",
        "helpless", "honest", "hopeful", "hopeless", "horrible", "huge", "human", "humble",
        "ideal", "identical", "ignorant", "illegal", "immediate", "immense", "impatient", "implicit",
        "impressive",
    )

    // صفات تقبل ness مصدراً وتُستخدم به.
    private val nessAdjectives = setOf(
        "happy", "sad", "kind", "dark", "weak", "ready", "busy", "easy",
        "heavy", "lonely", "lovely", "aware", "bitter", "blind", "bold", "calm",
        "careful", "clever", "close", "cold", "cool", "correct", "crazy", "cruel",
        "damp", "deaf", "deep", "dense", "dim", "dry", "eager", "empty",
        "fair", "false", "fat", "fierce", "firm", "fit", "flat", "fond",
        "foolish", "fresh", "full", "gentle", "glad", "good", "great", "grim",
        "guilty", "hard", "harsh", "helpless", "hopeless", "hot", "humble", "hungry",
        "idle", "keen", "lame", "large", "late", "lazy", "lean", "light",
        "likely", "lively", "loud", "low", "mad", "mild", "narrow", "nervous",
        "new", "old", "polite", "poor", "quick", "quiet", "real", "rich",
        "safe", "serious", "simple", "slow", "small", "soft", "strong", "thick",
        "thin", "thirsty", "true", "useful", "warm", "wide", "young", "absent",
        "absolute", "accurate", "active", "acute", "adequate", "alert", "appropriate", "arbitrary",
        "awkward", "blank", "brave", "brief", "bright", "broad", "capable", "casual",
        "cautious", "certain", "cheap", "cheerful", "civil", "comfortable", "common", "compact",
        "complete", "complex", "conscious", "constant", "convenient", "costly", "creative", "curious",
        "decent", "definite", "delicate", "dependent", "desperate", "detailed", "determined", "different",
        "difficult", "direct", "dirty", "disabled", "discrete", "distinct", "dizzy", "doubtful",
        "dramatic", "dull", "effective", "efficient", "elegant", "enormous", "equal", "essential",
        "exact", "excellent", "excited", "exclusive", "expensive", "explicit", "external", "extreme",
        "faint", "faithful", "fancy", "fearful", "feeble", "fine", "fixed", "flexible",
        "fluent", "foreign", "fragile", "free", "frequent", "friendly", "fruitful", "furious",
        "glorious", "gorgeous", "grateful", "greedy", "harmless", "healthy", "helpful", "hidden",
        "high", "holy", "honest", "hopeful", "horrible", "huge", "human", "ignorant",
        "immediate", "immense", "impressive",
    )

    // صفات تقبل un النفي وتُستخدم بها.
    private val unAdjectives = setOf(
        "happy", "able", "available", "aware", "certain", "clear", "comfortable", "common",
        "conscious", "fair", "fit", "fortunate", "friendly", "healthy", "important", "kind",
        "known", "likely", "lucky", "natural", "necessary", "popular", "possible", "ready",
        "real", "safe", "true", "welcome", "acceptable", "afraid", "attractive", "broken",
        "clean", "conventional", "cooperative", "desirable", "disciplined", "efficient", "equal", "familiar",
        "fashionable", "grateful", "helpful", "interested", "just", "lawful", "limited", "marked",
        "married",
    )

    private val doublingBases = setOf(
        "run", "swim", "stop", "plan", "sit", "get", "put", "cut",
        "big", "hot", "sad", "fat", "thin", "wet", "red", "begin",
        "forget", "prefer", "admit", "control", "permit", "occur",
        "regret", "equip", "grab", "drop", "shop", "chat", "rob",
        "hug", "nod", "pat", "rub", "slip", "step", "trip", "wrap",
        "grab", "drag", "drop", "nod", "pat", "pinch", "plot", "plug",
        "rob", "rub", "shop", "slip", "spot", "step", "stir", "strap",
        "tap", "tip", "trap", "trot", "tug", "wet", "red", "sad",
    )

    private fun endsConsonantY(word: String): Boolean =
        word.length >= 2 && word.endsWith('y') && word[word.length - 2] !in "aeiou"

    private fun doubled(word: String): String =
        if (word in doublingBases && word.last() !in "aeiouwxy") word + word.last() else word

    /** دالة الجمع بـ s وes وies: city تصير cities وbox تصير boxes. */
    fun englishPluralSForm(noun: String): String = addEnglishS(noun)

    /** دالة الغائب بـ s وes وies: study تصير studies وwatch تصير watches. */
    fun englishThirdPersonSForm(verb: String): String = when (verb) {
        "have" -> "has"
        "be" -> "is"
        "do" -> "does"
        "go" -> "goes"
        else -> addEnglishS(verb)
    }

    private fun addEnglishS(word: String): String = when {
        endsConsonantY(word) -> word.dropLast(1) + "ies"
        word.endsWith("s") || word.endsWith("x") || word.endsWith("z") ||
            word.endsWith("ch") || word.endsWith("sh") -> word + "es"
        word in setOf("hero", "tomato", "potato", "echo", "volcano") -> word + "es"
        word.endsWith("fe") -> word.dropLast(2) + "ves"
        word in setOf("life", "wife", "knife", "leaf", "wolf") ->
            if (word.endsWith("fe")) word.dropLast(2) + "ves" else word.dropLast(1) + "ves"
        else -> word + "s"
    }

    /** دالة ing مع حذف e ومضاعفة الحرف: write تصير writing وrun تصير running وbe تصير being. */
    fun englishIngForm(verb: String): String = when {
        verb == "be" -> "being"
        verb.endsWith("ie") -> verb.dropLast(2) + "ying"
        verb.endsWith("c") -> verb + "king"
        verb.endsWith("e") && !verb.endsWith("ee") && !verb.endsWith("ye") &&
            !verb.endsWith("oe") && verb.length > 2 -> verb.dropLast(1) + "ing"
        else -> doubled(verb) + "ing"
    }

    /** دالة الماضي المنتظم بـ ed: walk تصير walked وstudy تصير studied وstop تصير stopped. */
    fun englishRegularPastEdForm(verb: String): String = when {
        endsConsonantY(verb) -> verb.dropLast(1) + "ied"
        verb.endsWith("e") -> verb + "d"
        else -> doubled(verb) + "ed"
    }

    /** دالة التفضيل بـ er للصفات المعينة: big تصير bigger وhappy تصير happier. */
    fun englishComparativeErForm(adjective: String): String = when {
        endsConsonantY(adjective) -> adjective.dropLast(1) + "ier"
        adjective.endsWith("e") -> adjective + "r"
        else -> doubled(adjective) + "er"
    }

    /** دالة الأعلى بـ est للصفات المعينة: big تصير biggest وhappy تصير happiest. */
    fun englishSuperlativeEstForm(adjective: String): String = when {
        endsConsonantY(adjective) -> adjective.dropLast(1) + "iest"
        adjective.endsWith("e") -> adjective + "st"
        else -> doubled(adjective) + "est"
    }

    /** دالة الظرف بـ ly: quick تصير quickly وhappy تصير happily وgentle تصير gently. */
    fun englishAdverbLyForm(adjective: String): String = when (adjective) {
        "true" -> "truly"
        "whole" -> "wholly"
        "full" -> "fully"
        "public" -> "publicly"
        else -> when {
            endsConsonantY(adjective) -> adjective.dropLast(1) + "ily"
            adjective.endsWith("le") && adjective.length > 2 &&
                adjective[adjective.length - 3] !in "aeiou" -> adjective.dropLast(1) + "y"
            adjective.endsWith("ic") -> adjective + "ally"
            else -> adjective + "ly"
        }
    }

    /** دالة الملكية بـ 's ملتصقة: book تصير book's وcity تصير city's. */
    fun englishPossessiveApostropheSForm(noun: String): String = noun + "'s"

    /** دالة النفي بـ un ملتصقة: happy تصير unhappy. */
    fun englishUnPrefixForm(adjective: String): String = "un" + adjective

    /** دالة الإعادة بـ re ملتصقة: write تصير rewrite. */
    fun englishRePrefixForm(verb: String): String = "re" + verb

    /** دالة المصدر بـ ness: happy تصير happiness. */
    fun englishNessNounForm(adjective: String): String =
        if (endsConsonantY(adjective)) adjective.dropLast(1) + "iness" else adjective + "ness"

    /** دالة اسم الفاعل بـ er: teach تصير teacher وrun تصير runner. */
    fun englishAgentErNounForm(verb: String): String = when {
        endsConsonantY(verb) -> verb.dropLast(1) + "ier"
        verb.endsWith("e") && !verb.endsWith("ee") -> verb + "r"
        else -> doubled(verb) + "er"
    }

    /** دالة الصفة بـ ful: beauty تصير beautiful وhope تصير hopeful. */
    fun englishFulAdjectiveForm(noun: String): String =
        if (endsConsonantY(noun)) noun.dropLast(1) + "iful" else noun + "ful"

    /** دالة الصفة بـ less: hope تصير hopeless. */
    fun englishLessAdjectiveForm(noun: String): String = noun + "less"

    /** دالة القابلية بـ able: read تصير readable وrely تصير reliable. */
    fun englishAbleAdjectiveForm(verb: String): String = when {
        endsConsonantY(verb) -> verb.dropLast(1) + "iable"
        verb.endsWith("e") && verb !in setOf("see", "agree", "be") ->
            verb.dropLast(1) + "able"
        else -> verb + "able"
    }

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

    /** أول الكلمات المصنفة بترتيب أقسامها، للعرض على المستخدم. */
    fun englishFirstClassifiedWords(count: Int): List<String> =
        (verbs + countableNouns + gradableAdjectives).distinct().take(count)

    fun englishClassifiedWordCount(): Int =
        (verbs + countableNouns + gradableAdjectives + fulNouns + lessNouns +
            nessAdjectives + unAdjectives).distinct().size

    private val allForms: List<String> by lazy {
        (verbs + countableNouns + gradableAdjectives + fulNouns + lessNouns +
            nessAdjectives + unAdjectives).distinct()
            .flatMap { word -> englishFormsOf(word).map { it.second } }
            .distinct()
    }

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
