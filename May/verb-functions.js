/**
 * قوائم الأفعال بحسب دوال التصريف.
 * كل قسم يحتوي أصول الأفعال فقط، ولا يحتوي صيغًا مصرفة.
 * تُرتب الأفعال داخل كل دالة بحسب القسم الذي تنتمي إليه.
 *
 * الأقسام: صحيح، أجوف، ناقص، مضاعف، وأفعال خاصة/غير منتظمة.
 * مصدر الأفعال: verbs-with-forms.json؛ لا تُضاف صيغة إلا إذا كانت
 * موجودة بالفعل في قائمة صيغ الفعل.
 */

const SECTION_KEYS = {
  "صحيح": "sound",
  "أجوف/معتل الوسط": "hollow",
  "ناقص/معتل الآخر": "finalWeak",
  "مضاعف": "doubled",
  "فعل لهجي خاص": "dialectSpecial",
  "فعل غير منتظم": "irregular"
};

// مواقع الصيغ في قائمة كل فعل داخل ملف البيانات.
// null تعني أن هذا الموضع غير معتمد لهذا القسم.
const FORM_INDEX = {
  "صحيح": [0, 1, 2, null, 3, 4, 5, 6],
  "أجوف/معتل الوسط": [0, 1, 2, 3, 4, 5, 6, 7],
  "ناقص/معتل الآخر": [0, 1, 2, 3, 4, 5, 6, null],
  "مضاعف": [0, 1, 3, 4, 5, 7, 8, 9, 10],
  "فعل لهجي خاص": [0, 1, 2, 3, 4, 5, 6, 7],
  "فعل غير منتظم": [0, 1, 2, 3, 4, 5, 6, 7]
};

function buildSectionLists(entries, slot) {
  const sections = {
    sound: [],
    hollow: [],
    finalWeak: [],
    doubled: [],
    dialectSpecial: [],
    irregular: []
  };

  for (const entry of entries || []) {
    const section = SECTION_KEYS[entry.pattern];
    const index = FORM_INDEX[entry.pattern]?.[slot];

    if (!section || index == null) continue;
    if (!Array.isArray(entry.forms) || typeof entry.forms[index] !== "string") continue;

    // نخزن أصل الفعل فقط، ولا نضع الصيغة المصرفة في هذه القوائم.
    sections[section].push(entry.verb);
  }

  for (const key of Object.keys(sections)) {
    sections[key] = [...new Set(sections[key])];
  }
  return sections;
}

/** أصل الفعل كما هو، دون لاحقة. */
export function getBaseVerbs(entries) {
  return buildSectionLists(entries, 0);
}

/** الأفعال التي تقبل صيغة التاء. */
export function getTaVerbs(entries) {
  return buildSectionLists(entries, 1);
}

/** أفعال المخاطبة المؤنثة: تاء بعدها ياء، مثل كتبتي. */
export function getFeminineTiVerbs(entries) {
  return buildSectionLists(entries, 2);
}

/** أفعال الغائبة: تاء التأنيث، مثل كتبت. */
export function getThirdPersonFeminineVerbs(entries) {
  return buildSectionLists(entries, 3);
}

/** الأفعال التي تقبل نا. */
export function getNaVerbs(entries) {
  return buildSectionLists(entries, 4);
}

/** الأفعال التي تقبل وا. */
export function getWaVerbs(entries) {
  return buildSectionLists(entries, 5);
}

/** الأفعال التي تقبل تم. */
export function getTumVerbs(entries) {
  return buildSectionLists(entries, 6);
}

/** الأفعال التي تقبل توا. */
export function getTuwaVerbs(entries) {
  return buildSectionLists(entries, 7);
}

/** يسترجع كل الدوال في بنية واحدة؛ القيم داخل الأقسام أصول الأفعال فقط. */
export function getAllVerbFunctionLists(entries) {
  return {
    base: getBaseVerbs(entries),
    ta: getTaVerbs(entries),
    feminineTi: getFeminineTiVerbs(entries),
    thirdPersonFeminine: getThirdPersonFeminineVerbs(entries),
    na: getNaVerbs(entries),
    wa: getWaVerbs(entries),
    tum: getTumVerbs(entries),
    tuwa: getTuwaVerbs(entries)
  };
}
