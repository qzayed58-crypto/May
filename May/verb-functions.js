/**
 * أدوات تصريف أفعال اللهجات العربية.
 *
 * المبدأ: لا يكفي تصنيف الفعل إلى صحيح/أجوف/ناقص لتوليد كل صِيَغه
 * بصورة موثوقة؛ لذلك تُعتمد قائمة الصيغ الصريحة في ملف JSON لكل فعل.
 * القوالب أدناه أدوات مساعدة فقط، ولا ينبغي استخدامها بدل المراجعة المعجمية.
 */

export function uniqueForms(forms) {
  return [...new Set((forms || []).filter(x => typeof x === "string" && x.trim()))];
}

/** الصيغ الصحيحة الشائعة للفعل الصحيح؛ تُستخدم فقط إذا وافقها استعمال الفعل. */
export function conjugateSound(verb, overrides = {}) {
  const forms = overrides.forms || [
    verb, verb + "ت", verb + "تي", verb + "نا",
    verb + "وا", verb + "تم", verb + "توا"
  ];
  return uniqueForms(forms);
}

/** لا يُشتق الأجوف آليًا: مرّر صيغ الفعل المحفوظة في المعجم. */
export function conjugateHollow(verb, explicitForms = []) {
  if (!explicitForms.length) {
    throw new Error(`يلزم إدخال الصيغ الصريحة للفعل الأجوف: ${verb}`);
  }
  return uniqueForms(explicitForms);
}

/** لا يُشتق المضاعف آليًا. البدائل الإضافية خاصة بالمضاعف فقط. */
export function conjugateDoubled(verb, explicitForms = []) {
  if (!explicitForms.length) {
    throw new Error(`يلزم إدخال الصيغ الصريحة للفعل المضاعف: ${verb}`);
  }
  return uniqueForms(explicitForms);
}

/** صيغ المعتل الآخر تختلف بحسب الفعل واللهجة؛ تُمرر صراحة. */
export function conjugateFinalWeak(verb, explicitForms = []) {
  if (!explicitForms.length) {
    throw new Error(`يلزم إدخال الصيغ الصريحة للفعل المعتل الآخر: ${verb}`);
  }
  return uniqueForms(explicitForms);
}

/** للأفعال الشاذة أو ذات التصريف الخاص. */
export function conjugateIrregular(verb, explicitForms = []) {
  if (!explicitForms.length) {
    throw new Error(`يلزم إدخال الصيغ الصريحة للفعل غير المنتظم: ${verb}`);
  }
  return uniqueForms(explicitForms);
}

/** مدخل موحد: يسترجع الصيغ المعجمية الصريحة ولا يخترع صيغًا جديدة. */
export function getVerbForms(entry) {
  if (!entry || !Array.isArray(entry.forms) || !entry.forms.length) {
    throw new Error("مدخل الفعل لا يحتوي على قائمة صيغ صريحة.");
  }
  return uniqueForms(entry.forms);
}
