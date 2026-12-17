/**
 * نظام اقتراح تصريف الأفعال.
 *
 * البنية:
 * - تُخزّن الأفعال بأصولها فقط في verbs-with-forms.json.
 * - تُجمع الأفعال بحسب نوعها.
 * - لكل نوع دالة تحويل واحدة مشتركة، لا دالة لكل فعل.
 * - تحدد الدالة ما يُحذف أو يبقى أو يتغير، ثم تضيف اللاحقة.
 * - لا تُخزّن الصيغ المصرفة لكل فعل.
 */

const PATTERN_TO_GROUP = {
  "صحيح": "sound",
  "أجوف/معتل الوسط": "hollow",
  "ناقص/معتل الآخر": "finalWeak",
  "مضاعف": "doubled",
  "فعل لهجي خاص": "dialectSpecial",
  "فعل غير منتظم": "irregular"
};

const GROUP_NAMES = {
  sound: "الصحيح الآخر",
  hollow: "الأجوف",
  finalWeak: "معتل الآخر",
  doubled: "المضاعف",
  dialectSpecial: "الأفعال اللهجية الخاصة",
  irregular: "الأفعال غير المنتظمة"
};

/**
 * اللواحق مرتبة بحسب الصيغ المطلوبة.
 * الصيغة "هي" قد تشترك في اللاحقة المكتوبة مع صيغة أخرى،
 * لذلك يمكن أن تنتج قاعدة المجموعة أكثر من اقتراح.
 */
const SUFFIXES = {
  ta: "ت",
  feminineTi: "تي",
  na: "نا",
  wa: "وا",
  tum: "تم",
  tuwa: "توا"
};

/** يجمع أصول الأفعال فقط بحسب تصنيفها، مع إزالة التكرار. */
export function getVerbGroups(entries = []) {
  const groups = Object.fromEntries(
    Object.keys(GROUP_NAMES).map(key => [key, []])
  );

  for (const entry of entries) {
    const group = PATTERN_TO_GROUP[entry.pattern];
    if (!group || typeof entry.verb !== "string") continue;
    groups[group].push(entry.verb);
  }

  for (const group of Object.keys(groups)) {
    groups[group] = [...new Set(groups[group])];
  }

  return groups;
}

/** الأصول فقط، دون أي لواحق. */
export function getBaseVerbs(entries = []) {
  return getVerbGroups(entries);
}

/**
 * قاعدة الصحيح الآخر:
 * لا يُحذف شيء من أصل الفعل؛ تُضاف اللاحقة مباشرة.
 * الأفعال المعتلة الأول مثل وعد ووصل تبقى هنا ما دام آخرها صحيحًا.
 */
function transformSound(verb, suffix) {
  return [verb + suffix];
}

/**
 * قاعدة المعتل الآخر بالألف المقصورة:
 * تحذف ى من نهاية الأصل، ثم تضاف اللاحقة المحددة للصيغة.
 *
 * اللواحق التي حددها المستخدم لهذه المجموعة:
 * يت، ت، وا، ينا، يتي، تم، توا.
 */
const FINAL_WEAK_SUFFIXES = ["يت", "ت", "وا", "ينا", "يتي", "تم", "توا"];

function transformFinalWeak(verb, suffix) {
  if (!verb.endsWith("ى")) return [];
  const stem = verb.slice(0, -1);
  return [stem + suffix];
}

/**
 * الأجوف:
 * مكان قاعدة المجموعة الواحدة. يجب أن تحدد هذه القاعدة بحسب اللاحقة
 * متى يُحذف حرف العلة الأوسط ومتى يبقى، مع دعم الاستثناءات الجماعية.
 * لا نضع قاعدة تخمينية حتى لا تنتج اقتراحات خاطئة.
 */
function transformHollow() {
  return [];
}

/**
 * المضاعف:
 * مكان قاعدة المجموعة الواحدة، بما فيها البدائل اللهجية المتفق عليها
 * لصيغتي نحن وأنتم. لا تُعمم هذه البدائل على بقية المجموعات.
 */
function transformDoubled() {
  return [];
}

/** يحدد قاعدة التحويل المشتركة حسب تصنيف الفعل. */
function transformByGroup(verb, group, suffix) {
  switch (group) {
    case "sound":
      return transformSound(verb, suffix);
    case "finalWeak":
      return transformFinalWeak(verb, suffix);
    case "hollow":
      return transformHollow(verb, suffix);
    case "doubled":
      return transformDoubled(verb, suffix);
    default:
      return [];
  }
}

/**
 * ينتج اقتراحات الفعل من الأصل وتصنيفه.
 * تُعاد النتائج دون تكرار، ولا تُقرأ الصيغ القديمة من forms.
 */
export function suggestVerbForms(verb, entries) {
  const entry = (entries || []).find(item => item.verb === verb);
  if (!entry) return [];

  const group = PATTERN_TO_GROUP[entry.pattern];
  if (!group) return [];

  if (group === "finalWeak") {
    return [...new Set(
      FINAL_WEAK_SUFFIXES.flatMap(suffix =>
        transformFinalWeak(verb, suffix)
      )
    )];
  }

  const suffixes = Object.values(SUFFIXES);
  return [...new Set(
    suffixes.flatMap(suffix =>
      transformByGroup(verb, group, suffix)
    )
  )];
}

/** يعرض أصول كل مجموعة واللواحق المعرفة لها، دون تصريف الأفعال مسبقًا. */
export function getVerbFunctionLists(entries = []) {
  return {
    groups: getVerbGroups(entries),
    suffixes: SUFFIXES,
    finalWeakSuffixes: FINAL_WEAK_SUFFIXES
  };
}

export { GROUP_NAMES, SUFFIXES, FINAL_WEAK_SUFFIXES };
