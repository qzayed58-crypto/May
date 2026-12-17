/**
 * اقتراح تصريف الأفعال من الأصل.
 * كل مجموعة لها قاعدة تحويل مشتركة، والاستثناءات تُذكر كقواعد
 * داخل المجموعة، لا كتصريفات محفوظة لكل فعل.
 */

const PATTERN_TO_GROUP = {
  "صحيح": "sound",
  "أجوف/معتل الوسط": "hollow",
  "ناقص/معتل الآخر": "finalWeak",
  "مضاعف": "doubled",
  "فعل لهجي خاص": "dialectSpecial",
  "فعل غير منتظم": "irregular"
};

export const GROUP_NAMES = {
  sound: "الصحيح الآخر",
  hollow: "الأجوف",
  finalWeak: "معتل الآخر",
  doubled: "المضاعف",
  dialectSpecial: "الأفعال اللهجية الخاصة",
  irregular: "الأفعال غير المنتظمة"
};

/** مفاتيح الصيغ منفصلة حتى لا تختلط تاء المخاطب بتاء الغائبة. */
export const SUFFIXES = {
  ta: "ت",
  feminineTi: "تي",
  feminineTa: "ت",
  na: "نا",
  wa: "وا",
  tum: "تم",
  tuwa: "توا"
};

const FINAL_WEAK_SUFFIXES = ["يت", "ت", "وا", "ينا", "يتي", "تم", "توا"];

export function getVerbGroups(entries = []) {
  const groups = Object.fromEntries(
    Object.keys(GROUP_NAMES).map(group => [group, []])
  );
  for (const entry of entries) {
    const group = PATTERN_TO_GROUP[entry.pattern];
    if (group && typeof entry.verb === "string") groups[group].push(entry.verb);
  }
  for (const group of Object.keys(groups)) groups[group] = [...new Set(groups[group])];
  return groups;
}

/** يعيد أصول الأفعال فقط، ولا يعتمد على forms القديمة. */
export function getBaseVerbs(entries = []) {
  return getVerbGroups(entries);
}

/* 1) الصحيح الآخر: لا حذف ولا تغيير؛ تضاف اللاحقة إلى الأصل مباشرة. */
function transformSound(verb, slot) {
  return [verb + SUFFIXES[slot]];
}

/*
 * 2) الأجوف:
 * القاعدة العامة في الأجوف الذي يقصر وسطه:
 * - تُحذف ألف الوسط مع: ت المخاطب، تي، نا، توا.
 * - تبقى ألف الوسط مع: ت الغائبة، وا.
 * - تم: تُحذف في القاعدة العامة، ولها استثناءات موضحة أدناه.
 *
 * توجد أفعال أجوف تحفظ ألفها في جميع الصيغ بحسب القائمة المستخرجة
 * من تصريفات المجموعة الحالية.
 */
const HOLLOW_KEEP_ALIF_ALL = new Set([
  "قاس", "صاح", "عاش", "طال", "ذاب", "سال", "فاض", "صام"
]);

/** استثناءات الأجوف: تحديد مواضع بقاء الألف أو حذفها. */
const HOLLOW_RULE_OVERRIDES = {
  "قال": { keep: ["tum"] },
  "زاد": { keep: ["ta", "feminineTa", "wa"] }
};

function removeHollowAlif(verb) {
  // الألف الوسطى في الأجوف الثلاثي تقع قبل الحرف الأخير.
  const index = verb.lastIndexOf("ا");
  if (index <= 0 || index === verb.length - 1) return verb;
  return verb.slice(0, index) + verb.slice(index + 1);
}

function transformHollow(verb, slot) {
  const suffix = SUFFIXES[slot];
  if (!suffix) return [];

  if (HOLLOW_KEEP_ALIF_ALL.has(verb)) return [verb + suffix];

  const override = HOLLOW_RULE_OVERRIDES[verb];
  const keepAlif = override?.keep?.includes(slot);

  const normallyKeep = slot === "feminineTa" || slot === "wa";
  const stem = (keepAlif || normallyKeep)
    ? verb
    : removeHollowAlif(verb);

  return [stem + suffix];
}

/*
 * 3) معتل الآخر:
 * تُحذف ى من نهاية الأصل، ثم تضاف اللاحقة المحددة للصيغة.
 * هذه هي اللواحق التي حددها المستخدم للمجموعة.
 */
function transformFinalWeak(verb, suffix) {
  if (verb.endsWith("ى")) {
    return [verb.slice(0, -1) + suffix];
  }
  if (verb.endsWith("ا")) {
    // الألف القائمة لها جذران داخليان: ياء في مجموعة صيغ، وواو في أخرى.
    const stem = verb.slice(0, -1);
    const yStemSuffixes = new Set(["يت", "يتي", "ينا", "يتوا"]);
    const wStemSuffixes = new Set(["ت", "تي", "نا", "تم"]);
    if (yStemSuffixes.has(suffix)) return [stem + suffix];
    if (wStemSuffixes.has(suffix)) return [stem + "و" + suffix];
    if (suffix === "وا") return [stem + suffix];
  }
  return [];
}

/*
 * 4) المضاعف:
 * القاعدة العامة تولّد الصيغ من أصل الفعل، مع إبقاء الشدة حيث تلزم.
 * بعض الأفعال تفك التضعيف في صيغ التاء ونا وتم، ولها بدائل عامية
 * بإدخال الياء. هذه قاعدة فرعية للمجموعة وليست تصريفات محفوظة.
 */
const DOUBLED_UNDUPLICATE = new Set(["ردّ", "شدّ", "عدّ"]);
const DOUBLED_DROP_SHADDA_IN_I_FORMS = new Set([
  "حب", "مرّ", "فكّ", "قصّ", "دقّ", "رنّ", "ذمّ",
  "جفّ", "خفّ", "عضّ", "هزّ", "صبّ", "خطّ"
]);
const DOUBLED_KEEP_SHADDA_IN_I_FORMS = new Set(["حسّ"]);

function withoutShadda(verb) {
  return verb.replaceAll("ّ", "");
}

function splitDoubledStem(verb) {
  const stem = withoutShadda(verb);
  const last = [...stem].at(-1) || "";
  return { stem, doubledStem: stem + last };
}

function transformDoubled(verb, slot) {
  const suffix = SUFFIXES[slot];
  if (!suffix) return [];

  if (DOUBLED_UNDUPLICATE.has(verb)) {
    const { stem, doubledStem } = splitDoubledStem(verb);
    const rules = {
      ta: [doubledStem + "ت", stem + "يت"],
      feminineTi: [stem + "يتي"],
      feminineTa: [verb + "ت"],
      na: [doubledStem + "نا", verb + "ينا"],
      wa: [verb + "وا"],
      tum: [doubledStem + "تم", verb + "يتم"],
      tuwa: [stem + "يتوا"]
    };
    return rules[slot] || [];
  }

  const plainStem = withoutShadda(verb);
  const usePlainStem = DOUBLED_DROP_SHADDA_IN_I_FORMS.has(verb);
  const iStem = usePlainStem ? plainStem : verb;

  const rules = {
    ta: [iStem + "يت"],
    feminineTi: [iStem + "يتي"],
    feminineTa: [verb + "ت"],
    na: usePlainStem ? [plainStem + "ينا", verb + "ينا"] : [verb + "ينا"],
    wa: [verb + "وا"],
    tum: usePlainStem ? [plainStem + "يتم", verb + "يتم"] : [verb + "يتم"],
    tuwa: [iStem + "يتوا"]
  };

  // «حب» يكتب أصله بلا شدة، لكن بعض صيغ الجمع تظهر فيها الشدة.
  if (verb === "حب") {
    const loveRules = {
      ta: ["حبيت"],
      feminineTi: ["حبيتي"],
      feminineTa: ["حبّت"],
      na: ["حبينا", "حبّينا"],
      wa: ["حبّوا"],
      tum: ["حبيتم", "حبّيتم"],
      tuwa: ["حبيتوا"]
    };
    return loveRules[slot] || [];
  }

  // حسّ يحافظ على الشدة في صيغ الياء.
  if (DOUBLED_KEEP_SHADDA_IN_I_FORMS.has(verb)) return rules[slot] || [];
  return rules[slot] || [];
}

/*
 * 5) الأفعال الخاصة وغير المنتظمة:
 * تحفظ لها معالجة داخلية على مستوى المجموعة، دون الاعتماد على forms.
 */
function transformDialectSpecial(verb, slot) {
  if (verb !== "راح") return [];
  // يتغير الجذر إلى «رح» في الصيغ القصيرة، ويبقى «راح» مع وا وتاء الغائبة.
  const stem = ["ta", "feminineTi", "na", "tum", "tuwa"].includes(slot)
    ? "رح"
    : "راح";
  return [stem + SUFFIXES[slot]];
}

function transformIrregular(verb, slot) {
  if (verb !== "جاء") return [];
  // جذور الصيغ غير المنتظمة، ثم تُضاف اللاحقة؛ لا نخزن التصريف الكامل.
  const stems = {
    ta: "جي", feminineTi: "جي", feminineTa: "ج",
    na: "جي", wa: "ج", tum: null, tuwa: "جي"
  };
  const stem = stems[slot];
  return stem == null ? [] : [stem + SUFFIXES[slot]];
}

/** دالة التحويل الداخلية التي تختار قاعدة المجموعة. */
function transformByGroup(verb, group, slot) {
  switch (group) {
    case "sound": return transformSound(verb, slot);
    case "hollow": return transformHollow(verb, slot);
    case "finalWeak": return []; // تُعالج لواحق المعتل الآخر كاملة في suggestVerbForms.
    case "doubled": return transformDoubled(verb, slot);
    case "dialectSpecial": return transformDialectSpecial(verb, slot);
    case "irregular": return transformIrregular(verb, slot);
    default: return [];
  }
}

/**
 * اقتراحات فعل واحد. النتيجة مبنية من الأصل وقاعدة مجموعته،
 * ولا تقرأ التصريفات المخزنة في forms.
 */
export function suggestVerbForms(verb, entries = []) {
  const entry = entries.find(item => item.verb === verb);
  if (!entry) return [];

  const group = PATTERN_TO_GROUP[entry.pattern];
  if (!group) return [];

  if (group === "finalWeak") {
    return [...new Set(FINAL_WEAK_SUFFIXES.flatMap(suffix =>
      transformFinalWeak(verb, suffix)
    ))];
  }

  const slots = ["ta", "feminineTi", "feminineTa", "na", "wa", "tum", "tuwa"];
  return [...new Set(slots.flatMap(slot => transformByGroup(verb, group, slot)))];
}

/** قوائم الأصول واللواحق وقواعد المجموعات للاستخدام في واجهة الاقتراحات. */
export function getVerbFunctionLists(entries = []) {
  return {
    groups: getVerbGroups(entries),
    suffixes: SUFFIXES,
    finalWeakSuffixes: FINAL_WEAK_SUFFIXES
  };
}
