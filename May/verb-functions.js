/**
 * دوال تصريف الأفعال.
 * كل دالة تجمع أصول الأفعال التي تقبل الصيغة المحددة.
 * لا تُكتب الصيغ المصرفة هنا؛ تُخزّن الأفعال بأصولها فقط.
 *
 * الدوال:
 * 1) الأصل
 * 2) ت
 * 3) تي للمؤنث المخاطب
 * 4) نا
 * 5) وا
 * 6) تم
 * 7) توا
 *
 * تُقسّم الأصول داخل كل دالة بحسب قسم الفعل، لأن بعض الأقسام
 * تحتاج إلى تغيير في بنية الفعل قبل إلحاق الحرف.
 */

const SECTIONS = {
  "صحيح": "sound",
  "أجوف/معتل الوسط": "hollow",
  "ناقص/معتل الآخر": "finalWeak",
  "مضاعف": "doubled",
  "فعل لهجي خاص": "dialectSpecial",
  "فعل غير منتظم": "irregular"
};

function makeLists(entries, indexesForEntry) {
  const result = {
    sound: [],
    hollow: [],
    finalWeak: [],
    doubled: [],
    dialectSpecial: [],
    irregular: []
  };

  for (const entry of entries || []) {
    const section = SECTIONS[entry.pattern];
    if (!section || !Array.isArray(entry.forms)) continue;

    const indexes = indexesForEntry(entry);
    if (!indexes.some(index => index != null && typeof entry.forms[index] === "string")) continue;

    result[section].push(entry.verb);
  }

  for (const key of Object.keys(result)) {
    result[key] = [...new Set(result[key])];
  }
  return result;
}

/** الأصول فقط، دون أي لاحقة أو تصريف. */
export function getBaseVerbs(entries) {
  return makeLists(entries, () => [0]);
}

/** الأفعال التي تقبل لاحقة التاء. تشمل اختلاف بنية الأجوف والمضاعف. */
export function getTaVerbs(entries) {
  return makeLists(entries, entry => {
    switch (entry.pattern) {
      case "صحيح": return [1];
      case "أجوف/معتل الوسط": return [1, 3];
      case "ناقص/معتل الآخر": return [1, 3];
      case "مضاعف": return [1, 2, 4];
      default: return [1, 3];
    }
  });
}

/** الأفعال التي تقبل ياء المخاطبة المؤنثة: مثل كتبتي. */
export function getFeminineTiVerbs(entries) {
  return makeLists(entries, entry => {
    switch (entry.pattern) {
      case "صحيح": return [2];
      case "أجوف/معتل الوسط": return [2];
      case "ناقص/معتل الآخر": return [2];
      case "مضاعف": return [3];
      default: return [2];
    }
  });
}

/** الأفعال التي تقبل نا. */
export function getNaVerbs(entries) {
  return makeLists(entries, entry => {
    switch (entry.pattern) {
      case "صحيح": return [3];
      case "أجوف/معتل الوسط": return [4];
      case "ناقص/معتل الآخر": return [4];
      case "مضاعف": return [5, 6];
      default: return [4];
    }
  });
}

/** الأفعال التي تقبل وا. */
export function getWaVerbs(entries) {
  return makeLists(entries, entry => {
    switch (entry.pattern) {
      case "صحيح": return [4];
      case "أجوف/معتل الوسط": return [5];
      case "ناقص/معتل الآخر": return [5];
      case "مضاعف": return [7];
      default: return [5];
    }
  });
}

/** الأفعال التي تقبل تم. */
export function getTumVerbs(entries) {
  return makeLists(entries, entry => {
    switch (entry.pattern) {
      case "صحيح": return [5];
      case "أجوف/معتل الوسط": return [6];
      case "ناقص/معتل الآخر": return [6];
      case "مضاعف": return [8, 9];
      default: return [6];
    }
  });
}

/** الأفعال التي تقبل توا. */
export function getTuwaVerbs(entries) {
  return makeLists(entries, entry => {
    switch (entry.pattern) {
      case "صحيح": return [6];
      case "أجوف/معتل الوسط": return [7];
      case "ناقص/معتل الآخر": return [6];
      case "مضاعف": return [10];
      default: return [7];
    }
  });
}

/** الدوال السبع مجتمعة؛ كل قيمة تحتوي أصول الأفعال فقط. */
export function getAllVerbFunctionLists(entries) {
  return {
    base: getBaseVerbs(entries),
    ta: getTaVerbs(entries),
    feminineTi: getFeminineTiVerbs(entries),
    na: getNaVerbs(entries),
    wa: getWaVerbs(entries),
    tum: getTumVerbs(entries),
    tuwa: getTuwaVerbs(entries)
  };
}
