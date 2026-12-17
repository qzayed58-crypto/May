/**
 * محرك اقتراحات الأفعال:
 * تُخزّن أصول الأفعال فقط داخل دوال مجموعاتها.
 * التصريفات تُولّد عند الطلب ولا تُقرأ من قوائم forms.
 */

export const GROUP_NAMES = {
  sound: "الصحيح",
  hollow: "الأجوف",
  finalWeak: "معتل الآخر",
  doubled: "المضاعف",
  dialectSpecial: "الأفعال اللهجية الخاصة",
  irregular: "الأفعال غير المنتظمة",
  alifHamza: "الأفعال المنتهية بألف وهمزة"
};

export const SUFFIXES = {
  ta: "ت",
  feminineTi: "تي",
  feminineTa: "ت",
  na: "نا",
  wa: "وا",
  tum: "تم",
  tuwa: "توا"
};

const SLOTS = ["ta", "feminineTi", "feminineTa", "na", "wa", "tum", "tuwa"];
const FINAL_WEAK_SUFFIXES = ["يت", "ت", "وا", "ينا", "يتي", "تم", "توا", "ي"];

/* 1) الصحيح: أصول المجموعة موجودة هنا، والتصريف يُولّد بإضافة النهاية. */
function transformSound(verb, slot) {
  const roots = [
  "رجع",
  "وصل",
  "دخل",
  "خرج",
  "طلع",
  "نزل",
  "سافر",
  "قعد",
  "جلس",
  "وقف",
  "أكل",
  "شرب",
  "طبخ",
  "غسل",
  "نظف",
  "لبس",
  "خلع",
  "فتح",
  "قفل",
  "مسك",
  "ترك",
  "حط",
  "شال",
  "أخذ",
  "دفع",
  "حسب",
  "صرف",
  "كسب",
  "خسر",
  "اشتغل",
  "درس",
  "تعلم",
  "علّم",
  "قرأ",
  "كتب",
  "رسم",
  "لعب",
  "بدأ",
  "خلص",
  "استمر",
  "حاول",
  "قدر",
  "احتاج",
  "كره",
  "فضّل",
  "اختار",
  "قرر",
  "وافق",
  "رفض",
  "وعد",

  "تذكر",
  "عرف",
  "فهم",
  "ظن",
  "فكر",
  "زعل",
  "فرح",
  "ضحك",
  "تعب",
  "مرض",
  "طالع",
  "تفرج",
  "سمع",
  "شمّ",
  "لمس",
  "كان",
  "تكلم",
  "سأل",
  "جاوب",
  "سكت",
  "انتظر",
  "قابل",
  "طلب",
  "أعاد",
  "كرر",
  "أكمل",
  "جهز",
  "حضر",
  "تأخر",
  "استعجل",
  "تقدم",
  "تأكد",
  "جرب",
  "استخدم",
  "أغلق",
  "شغل",
  "تحرك",
  "عبر",
  "فات",
  "هرب",
  "ظهر",
  "طاح",
  "وقع",
  "رفع",
  "سحب",
  "جذب",
  "ربط",
  "قطع",
  "كسر",
  "صلح",
  "أصلح",
  "هدم",
  "حفر",
  "زرع",
  "حصد",
  "جمع",
  "فرّق",
  "وزع",
  "خلط",
  "فصل",
  "رتب",
  "نظم",
  "نظّف",
  "مسح",
  "كنس",
  "نشر",
  "خزن",
  "حفظ",
  "ضيّع",
  "فقد",
  "وجد",
  "دور",
  "بحث",
  "فتش",
  "اكتشف",
  "لاحظ",
  "راقب",
  "تابع",
  "راجع",
  "قارن",
  "اختبر",
  "فحص",
  "وزن",
  "سجّل",
  "نسخ",
  "لصق",
  "طبع",
  "أرسل",
  "استلم",
  "بعث",
  "اتصل",
  "حوّل",
  "نقل",
  "شارك",
  "حذف",
  "ثبت",
  "نزّل",
  "حمّل",
  "عرض",
  "شرح",
  "وضح",
  "فسر",
  "ترجم",
  "نطق",
  "لفظ",
  "همس",
  "صرخ",
  "استفسر",
  "ناقش",
  "جادل",
  "أقنع",
  "نصح",
  "حذر",
  "اعتذر",
  "شكر",
  "مدح",
  "انتقد",
  "اعتبر",
  "توقع",
  "اعتقد",
  "صدّق",
  "كذّب",
  "شكّ",
  "تأمل",
  "تخيل",
  "ركز",
  "انتبه",
  "استوعب",
  "درّب",
  "تمرّن",
  "ذاكر",
  "بغض",
  "أعجب",
  "استمتع",
  "انبسط",
  "تضايق",
  "انزعج",
  "استغرب",
  "اندهش",
  "خجل",
  "ارتاح",
  "اطمأن",
  "قلق",
  "توتر",
  "غضب",
  "عصّب",
  "هدأ",
  "حزن",
  "ابتسم",
  "تنفس",
  "عطس",
  "سعل",
  "تثاءب",
  "جاع",
  "عطش",
  "شبع",
  "برد",
  "حرّ",
  "سخن",
  "دفا",
  "شفي",
  "مات",
  "كبر",
  "صغر",
  "نقص",
  "قصر",
  "ثقل",
  "قوي",
  "ضعف",
  "نشط",
  "تحسن",
  "تغير",
  "تبدل",
  "نضج",
  "فسد",
  "خرب",
  "علق",
  "اشتعل",
  "تجمد",
  "طفح",
  "نشف",
  "بلل",
  "اتسخ",
  "توسخ",
  "لمع",
  "اجتمع",
  "تفرق",
  "اتفق",
  "اختلف",
  "تناسب",
  "توفر",
  "استحق",
  "نفع",
  "ضرّ",
  "فاد",
  "ساعد",
  "عاون",
  "خدم",
  "اهتم",
  "استقبل",
  "ودع",
  "صاحب",
  "رافق",
  "تبع",
  "لحق",
  "سبق",
  "نافس",
  "تعادل",
  "استسلم",
  "انتصر",
  "انهزم",
  "هدد",
  "سيطر",
  "حكم",
  "أمر",
  "سمح",
  "منع",
  "أجبر",
  "تجاهل",
  "احترم",
  "أطاع",
  "خالف",
  "التزم",
  "تهرب",
  "عجز",
  "استطاع",
  "استحال",
  "أمكن",
  "سهل",
  "استغفر",
  "استنجد",
  "تخاصم",
  "تجوّل",
  "تظاهر",
  "تجرّأ",
  "وعظ",
  "صادف",
  "حنق",
  "هجم",
  "عطّر",
  "عصد",
  "فلّس",
  "طفّر",
  "كفر",
  "أحبّ",
  "أصبح",
  "سامح",
  "جامل",
  "عالج",
  "ناشد",
  "بادر",
  "فارق",
  "استأنف",
  "استورد",
  "استهلك",
  "استند",
  "تسامح",
  "تعايش",
  "تعارض",
  "تواجد",
  "استبعد",
  "ناقض",
  "صادر",
  "اتجوز",
  "اتخانق",
  "اتعود",
  "اتولد",
  "خطط",
  "قصد",
  "استبدل",
  "بدل",
  "عدل",
  "صحح",
  "طور",
  "أنشأ",
  "اخترع",
  "ابتكر",
  "صنع",
  "فعل",
  "فجر",
  "أدار",
  "أشرف",
  "استثمر",
  "وفر",
  "ادخر",
  "استدان",
  "أقرض",
  "سدد",
  "كلف",
  "استأجر",
  "أجر",
  "امتلك",
  "ملك",
  "احتفظ",
  "حجز",
  "استعار",
  "استلف",
  "وهب",
  "تبرع",
  "ساهم",
  "انسحب",
  "غادر",
  "سكن",
  "انتقل",
  "هاجر",
  "اقترب",
  "ابتعد",
  "تجاوز",
  "اجتاز",
  "لجأ",
  "استضاف",
  "رحب",
  "صافح",
  "عانق",
  "قبّل",
  "ضرب",
  "رفس",
  "صفع",
  "خدش",
  "جرح",
  "قتل",
  "أنقذ",
  "دافع",
  "هاجم",
  "حارب",
  "قاتل",
  "تمدد",
  "اهتز",
  "ارتجف",
  "لوّح",
  "أشار",
  "حضن",
  "حلق",
  "اغتسل",
  "استحم",
  "توضأ",
  "أفطر",
  "اعتمر",
  "احتفل",
  "هنأ",
  "بارك",
  "تزين",
  "تجمل",
  "تناول",
  "ذاق",
  "تذوق",
  "بلع",
  "مضغ",
  "قلي",
  "شوي",
  "سلق",
  "خبز",
  "عجن",
  "عصر",
  "سكب",
  "ملأ",
  "فرغ",
  "شطف",
  "جفف",
  "صفّ",
  "كدس",
  "رصّ",
  "دهَن",
  "زين",
  "علّق",
  "فكك",
  "شبك",
  "شحن",
  "فرّغ",
  "عبأ",
  "ولّع",
  "أطفأ",
  "كشف",
  "ستر",
  "أظهر",
  "أنار",
  "أظلم",
  "صور",
  "التقط",
  "لوّن",
  "حلّ",
  "استنتج",
  "خمّن",
  "قيّم",
  "أنكر",
  "اعترف",
  "شهد",
  "أقسم",
  "حلف",
  "استيقظ",
  "نهض",
  "سهر",
  "رقد",
  "صحصح",
  "تنبه",
  "استقر",
  "ركب",
  "حمل",
  "نفض",
  "طرق",
  "توقف",
  "خطب",
  "تزوج",
  "طلق",
  "انفصل",
  "تصالح",
  "تشاجر",
  "تعارف",
  "أنجب",
  "ولد",
  "رزق",
  "أرضع",
  "تبنّى",
  "نجح",
  "رسب",
  "تفوق",
  "اجتهد",
  "فشل",
  "ربح",
  "استأذن",
  "قدّم",
  "سلّم",
  "عرّف",
  "راسل",
  "أبلغ",
  "أخبر",
  "أعلن",
  "استمع",
  "رقع",
  "خيط",
  "نسج",
  "أثبت",
  "صبغ",
  "دفن",
  "ذبح",
  "تأثر",
  "تراجع",
  "اعتمد",
  "غرس",
  "قطف",
  "قشر",
  "بشر",
  "فرم",
  "طحن",
  "خفق",
  "قلّب",
  "جرّع",
  "أمّن",
  "ضمن",
  "كفل",
  "تطوع",
  "حاور",
  "فاوض",
  "ساوم",
  "فصّل",
  "اختصر",
  "لخّص",
  "دوّن",
  "تخلص",
  "استحضر",
  "تنبأ",
  "تباطأ",
  "أسرع",
  "هرول",
  "ركض",
  "قفز",
  "تحمل",
  "تزحلق",
  "تعثر",
  "انزلق",
  "اصطدم",
  "قبض",
  "أمسك",
  "صفّر",
  "تسلق",
  "هبط",
  "صعد",
  "استكشف",
  "استرد",
  "استرجع",
  "حصل",
  "اكتسب",
  "صمم",
  "برمج",
  "حدّث",
  "عطّل",
  "سكّر",
  "عاين",
  "تفقد",
  "أدرك",
  "ابتلع",
  "اختنق",
  "انسكب",
  "انحرق",
  "احترق",
  "تسرب",
  "انقلب",
  "انحشر",
  "انحرف",
  "انفلت",
  "انطلق",
  "استقل",
  "استعمل",
  "انبهر",
  "انبثق",
  "انغلق",
  "انفضح",
  "انخدع",
  "انصدم",
  "اندفع",
  "اندمج",
  "انقسم",
  "انسرق",
  "اكتمل",
  "تغلب",
  "انكمش",
  "انتفخ",
  "ارتفع",
  "انخفض",
  "استعد",
  "استغرق",
  "أبدع",
  "تسلم",
  "أبعد",
  "أحرز",
  "أسقط",
  "تجنب",
  "أفسد",
  "كافح",
  "تدارك",
  "ساند",
  "تفاهم",
  "تعاون",
  "تنافس",
  "تشاور",
  "تواصل",
  "تبادل",
  "تسبب",
  "تعهد",
  "تفرغ",
  "تسوق",
  "تجمع",
  "تأهل",
  "تأقلم",
  "تكيّف",
  "تهاوش",
  "تعارك",
  "جرف",
  "صفّف",
  "سلخ",
  "حلب",
  "حرث",
  "غرز",
  "أرشف",
  "وثب",
  "أبحر",
  "انقرض",
  "انشطر",
  "انحسر",
  "أسرف",
  "ناضل",
  "تواعد",
  "غرق",
  "خطف",
  "قهر",
  "ظلم",
  "دعس",
  "دهس",
  "سحق",
  "طمر",
  "قصف",
  "خنق",
  "هزم",
  "صدم",
  "حرق",
  "حبس",
  "سجن",
  "طعن",
  "خدع",
  "كبّس",
  "طرد",
  "رجم",
  "ركل",
  "جلد",
  "نقع",
  "خزق",
  "كتم",
  "قحم",
  "طمس",
  "فصم",
  "قصم",
  "خرم",
  "خرق",
  "ثقب",
  "ثلم",
  "شرخ",
  "شلع",
  "قلب",
  "صعق",
  "لسع",
  "قرص",
  "لدغ",
  "جلط",
  "شلح",
  "فحم",
  "خمد",
  "خبط",
  "زنق",
  "زعق",
  "بصق",
  "عفس",
  "دعك",
  "فرك",
  "قرّب",
  "بعّد",
  "زوّد",
  "خبّط",
  "رزع",
  "لطش",
  "نشل",
  "شفط",
  "بلّش",
  "طنّش",
  "هزّأ",
  "فرفش",
  "توهق",
  "ورّط",
  "فضح",
  "بهذل",
  "زحف",
  "نبح",
  "خربش",
  "نقز",
  "فرج",
  "حصر",
  "ذهل",
  "بتر",
  "فرط",
  "فرش",
  "عدم",
  "حرم",
  "فرق",
  "ضغط",
  "ذكر",
  "رسل",
  "عمل",
  "همر",
  "همك",
  "غمس",
  "خرط",
  "كفأ",
  "حجب",
  "قشع",
  "فرد",
  "قذف",
  "ضبط",
  "سرق",
  "صبر",
  "ندم",
  "حسد",
  "بخل",
  "غلب",
  "سخر",
  "تألم",
  "ارتبك",
  "انحرج",
  "تورط",
  "تردد",
  "تذمر",
  "تشجع",
  "حشر",
  ];
  if (verb == null) return roots;
  if (!roots.includes(verb) || !SUFFIXES[slot]) return [];
  return [verb + SUFFIXES[slot]];
}

/* مجموعة انـ التابعة للصحيح: لا تضم إلا أصولاً موجودة في مجموعة الصحيح. */
function getSoundInForms() {
  const eligible = new Set(["شرب","طبخ","غسل","لبس","فتح","قفل","مسك","ترك","حط","شال","قرأ","كتب","عرف","فهم","طلب","ربط","قطع","كسر","مسح","حذف","جرح","حجز","كشف","فجر","غرق","خطف","قهر","ظلم","دعس","دهس","سحق","طمر","قصف","سجن","طعن","رجم","ركل","جلد","خزق","قحم","طمس","فصم","قصم","خرم","خرق","ثقب","ثلم","شرخ","شلع","صعق","لسع","قرص","لدغ","جلط","شلح","خمد","ضرب","شغل","خبط","جذب","صرف","فرج","خنق","حصر","ذهل","بعث","بتر","فرط","فرش","عدم","حرم","حفظ","خلط","جمع","فرق","ضغط","طحن","كتم","حبس","طرد","سمع","ذكر","رسل","عمل","همر","همك","غمس","خرط","كفأ","حجب","قشع","فرد","سلخ","قذف","طبع","ضبط","قتل","خلع","دفع","حسب","خسر","درس","رفض","هرب","وقع","رفع","سحب","فصل","خزن","فقد","وجد","شرح","ترجم","لفظ","أرسل","ثبت","صلح","حفر","زرع","ركب","حمل","ستر","سأل","فسد","عرض","غرس","قطف","دفن","ذبح","صبغ","حلب","غرز","زنق","عفس","دعك","شفط","سرق","حشر","عصر","عجن","حرق","شوي"]);
  return transformSound().filter(root => eligible.has(root)).map(root => ({ root, form: root === "شوي" ? "انشوى" : "ان" + root }));
}
function transformSoundIn(verb, slot) {
  const pair = getSoundInForms().find(item => item.root === verb);
  if (verb == null) return getSoundInForms();
  if (!pair) return [];
  return slot == null ? [pair.form] : (SUFFIXES[slot] ? [pair.form + SUFFIXES[slot]] : []);
}


/*
 * 2) الأجوف: أصول المجموعة موجودة هنا.
 * نولّد جذراً فرعياً بحذف ألف الوسط من كل أصل.
 * نستخدم الأصل المحتفظ بالألف لضمير هي (ت) وهم (وا) فقط.
 * بقية الضمائر تُصرّف من الجذر الفرعي.
 */
function removeHollowAlif(verb) {
  const index = verb.lastIndexOf("ا");
  if (index <= 0 || index === verb.length - 1) return verb;
  return verb.slice(0, index) + verb.slice(index + 1);
}

function transformHollow(verb, slot) {
  const roots = [
  "استقال",
  "راح",
  "استعان",
  "بات",
  "سار",
  "صاد",
  "جاد",
  "شاد",
  "ماد",
  "أهان",
  "أراح",
  "هام",
  "قام",
  "نام",
  "جاب",
  "باع",
  "فاز",
  "خاف",
  "شاف",
  "صار",
  "قال",
  "غاب",
  "بان",
  "قاس",
  "صاح",
  "عاش",
  "زاد",
  "طال",
  "ذاب",
  "سال",
  "فاض",
  "زار",
  "صام",
  "أراد",
  "عاد",
  "ساق",
  "طار",
  "مال",
  "ضاق",
  "حار",
  "جار",
  "حام",
  "صان",
  "أصاب",
  "حاز",
  "أجاب",
  "استجاب",
  "أطال",
  "تاب",
  "أقام",
  "خاب",
  "طاب",
  "شاب",
  "أضاع",
  "هان",
  "لان",
  "دار",
  "ثار",
  "هاج",
  "فاح",
  "تاه",
  "استراح",
  "نال",
  "خاط",
  "أزال",
  "انحاز",
  "استفاد",
  "رام",
  "زاغ",
  "فاق",
  "هاب",
  "عاب",
  "زاح",
  "ساح",
  "غار",
  "انضاف",
  "داس",
  "غاظ",
  "طاف",
  "غاص",
  "خان",
  "احتار",
  "عاف",
  "أضاف",
  "صاع",
  "قاد",
  ];
  if (verb == null) return roots;
  if (!roots.includes(verb) || !SUFFIXES[slot]) return [];

  const derivedRoot = removeHollowAlif(verb);
  const keepOriginalFor = ["feminineTa", "wa"];
  const stem = keepOriginalFor.includes(slot) ? verb : derivedRoot;
  return [stem + SUFFIXES[slot]];
}

/* مجموعة انـ التابعة للأجوف: تتبع قاعدة الأجوف نفسها في الضمائر. */
function getHollowInForms() {
  const eligible = new Set(["شاف","قال","باع","داس","غاظ","أضاف","صاع","قاد"]);
  return transformHollow().filter(root => eligible.has(root)).map(root => ({ root, form: root === "أضاف" ? "انضاف" : "ان" + root }));
}
function transformHollowIn(verb, slot) {
  const pair = getHollowInForms().find(item => item.root === verb);
  if (verb == null) return getHollowInForms();
  if (!pair) return [];
  if (slot == null) return [pair.form];
  if (!SUFFIXES[slot]) return [];
  const derived = removeHollowAlif(pair.form);
  const stem = ["feminineTa","wa"].includes(slot) ? pair.form : derived;
  return [stem + SUFFIXES[slot]];
}


/* 3) معتل الآخر: تُحذف ى، ثم تُضاف النهاية المناسبة. */
function transformFinalWeak(verb, suffix) {
  const roots = [
  "سمى",
  "حمى",
  "دفى",
  "شفى",
  "نفى",
  "عفى",
  "غفى",
  "تباهى",
  "رأى",
  "تخفى",
  "عيّى",
  "اشتهى",
  "نأى",
  "استرضى",
  "سعى",
  "مضى",
  "بدا",
  "علا",
  "هدى",
  "روى",
  "سقى",
  "هوى",
  "تلقّى",
  "ترقّى",
  "أبدى",
  "أوفى",
  "مشى",
  "جرى",
  "صحى",
  "أعطى",
  "ودّى",
  "اشترى",
  "انتهى",
  "بغى",
  "تمنى",
  "بكى",
  "بقى",
  "حكى",
  "نادى",
  "أنهى",
  "طفّى",
  "عدى",
  "اختفى",
  "رمى",
  "بنى",
  "كوى",
  "طوى",
  "لقى",
  "اشتكى",
  "استحى",
  "تعافى",
  "استوى",
  "انطفى",
  "كفى",
  "اعتنى",
  "رعى",
  "التقى",
  "نوى",
  "سوى",
  "ألغى",
  "تخطى",
  "احتمى",
  "آذى",
  "انحنى",
  "استلقى",
  "صلى",
  "عزّى",
  "دعا",
  "ارتدى",
  "طلى",
  "عبّى",
  "دفّى",
  "غطى",
  "خبّى",
  "أخفى",
  "تهجّى",
  "تأنّى",
  "اهتدى",
  "استغنى",
  "اكتفى",
  "اعتدى",
  "ابتلى",
  "تخلّى",
  "تحلّى",
  "تسلّى",
  "تمشّى",
  "تغدّى",
  "تعشّى",
  "تصدّى",
  "تولّى",
  "تناسى",
  "تلاقى",
  "تدلّى",
  "تروّى",
  "تغنّى",
  "استدعى",
  "انتمى",
  "انقضى",
  "استثنى",
  "تمادى",
  "تجنّى",
  "توارى",
  "تأذى",
  "تنامى",
  "تجلّى",
  "تفادى",
  "تلافى",
  "تناهى",
  "تحاشى",
  "تراضى",
  "تسمّى",
  "ارتقى",
  "قلى",
  "استوفى",
  "استعلى",
  "تقاضى",
  "ارتضى",
  "ارتوى",
  "تغاضى",
  "تجرّى",
  "تقهّوى",
  "غثّى",
  "زكى",
  "فضى",
  "محى",
  "نسى",
  "شرى",
  "ثنى",
  "زوى",
  "نجا",
  "قضى",
  "وفى",
  "قسا",
  "سما",
  "برى",
  ];
  if (verb == null) return roots;
  if (!roots.includes(verb)) return [];
  if (verb.endsWith("ى")) return [verb.slice(0, -1) + suffix];
  if (verb.endsWith("ا")) {
    const stem = verb.slice(0, -1);
    const yStemSuffixes = new Set(["يت", "يتي", "ينا", "يتوا"]);
    const wStemSuffixes = new Set(["ت", "تي", "نا", "تم"]);
    if (yStemSuffixes.has(suffix)) return [stem + suffix];
    if (wStemSuffixes.has(suffix)) return [stem + "و" + suffix];
    if (suffix === "وا") return [stem + suffix];
  }
  return [];
}

/* مجموعة انـ التابعة لمعتل الآخر: تستخدم قاعدة حذف ى نفسها. */
function getFinalWeakInForms() {
  const eligible = new Set(["حكى","بنى","محى","نسى","شرى","ثنى","زوى","برى"]);
  return transformFinalWeak().filter(root => eligible.has(root)).map(root => ({ root, form: "ان" + root }));
}
function transformFinalWeakIn(verb, suffix) {
  const pair = getFinalWeakInForms().find(item => item.root === verb);
  if (verb == null) return getFinalWeakInForms();
  if (!pair) return [];
  if (suffix == null) return [pair.form];
  if (!FINAL_WEAK_SUFFIXES.includes(suffix)) return [];
  return pair.form.endsWith("ى") ? [pair.form.slice(0, -1) + suffix] : [];
}


/*
 * 4) المضاعف: قاعدة موحدة للمجموعة، مع اقتراح صيغ الياء البديلة.
 * لا توجد قوائم استثناءات داخلية لكل فعل.
 */
function withoutShadda(verb) {
  return verb.replaceAll("ّ", "");
}

function transformDoubled(verb, slot) {
  const roots = [
  "حجّ",
  "عزّ",
  "بزّ",
  "ضجّ",
  "طنّ",
  "لجّ",
  "نمّ",
  "بصّ",
  "دسّ",
  "حشّ",
  "خرّ",
  "قرّ",
  "فزّ",
  "زحّ",
  "طبّ",
  "حب",
  "حسّ",
  "ردّ",
  "مرّ",
  "شدّ",
  "فكّ",
  "قصّ",
  "عدّ",
  "دقّ",
  "رنّ",
  "ذمّ",
  "جفّ",
  "خفّ",
  "عضّ",
  "هزّ",
  "صبّ",
  "خطّ",
  "تمّ",
  "ضمّ",
  "لمّ",
  "لفّ",
  "ظلّ",
  "زلّ",
  "ملّ",
  "قلّ",
  "حكّ",
  "شقّ",
  "هبّ",
  "دبّ",
  "كفّ",
  "حطّ",
  "بلّ",
  "رشّ",
  "بثّ",
  "حثّ",
  "انحلّ",
  "انسلّ",
  "جرّ",
  "كبّ",
  "سدّ",
  "شلّ",
  "هدّ",
  "زفّ",
  "نفّ",
  "فشّ",
  "كشّ",
  "زقّ",
  "طقّ",
  "نطّ",
  "كحّ",
  "تفّ",
  ];
  if (verb == null) return roots;
  if (!roots.includes(verb) || !SUFFIXES[slot]) return [];

  return transformDoubledForm(verb, slot);
}

/* مجموعة انـ التابعة للمضاعف: تستخدم تصريف المضاعف نفسه. */
function getDoubledInForms() {
  const eligible = new Set(["شدّ","كفّ","جرّ","كبّ","سدّ","شلّ","هدّ","شقّ","فكّ"]);
  return transformDoubled().filter(root => eligible.has(root)).map(root => ({ root, form: "ان" + root }));
}
function transformDoubledForm(verb, slot) {
  if (!SUFFIXES[slot]) return [];
  const plain = withoutShadda(verb);
  const last = [...plain].at(-1) || "";
  const doubled = plain + last;
  const rules = {
    ta: [doubled + "ت", plain + "يت"],
    feminineTi: [plain + "يتي"],
    feminineTa: [verb + "ت"],
    na: [doubled + "نا", verb + "ينا"],
    wa: [verb + "وا"],
    tum: [doubled + "تم", verb + "يتم"],
    tuwa: [plain + "يتوا"]
  };
  return rules[slot] || [];
}
function transformDoubledIn(verb, slot) {
  const pair = getDoubledInForms().find(item => item.root === verb);
  if (verb == null) return getDoubledInForms();
  if (!pair) return [];
  return slot == null ? [pair.form] : transformDoubledForm(pair.form, slot);
}


/* 5) الأفعال اللهجية الخاصة: الأصول داخل الدالة نفسها. */
function transformDialectSpecial(verb, slot) {
  const roots = [];
  if (verb == null) return roots;
  if (!roots.includes(verb) || !SUFFIXES[slot]) return [];
  return [verb + SUFFIXES[slot]];
}
/* مجموعة انـ التابعة للأفعال اللهجية الخاصة؛ لا توجد أصول معتمدة حالياً. */
function getDialectSpecialInForms() { return []; }
function transformDialectSpecialIn() { return []; }


/* 6) الأفعال غير المنتظمة: الأصول داخل الدالة نفسها. */
function transformIrregular(verb, slot) {
  const roots = [];
  if (verb == null) return roots;
  if (!roots.includes(verb) || !SUFFIXES[slot]) return [];
  const stems = {
    ta: "جي", feminineTi: "جي", feminineTa: "ج",
    na: "جي", wa: "ج", tum: null, tuwa: "جي"
  };
  const stem = stems[slot];
  return stem == null ? [] : [stem + SUFFIXES[slot]];
}
/* مجموعة انـ التابعة لغير المنتظم؛ لا توجد أصول معتمدة حالياً. */
function getIrregularInForms() { return []; }
function transformIrregularIn() { return []; }




/*
 * 7) الأفعال المنتهية بألف وهمزة:
 * الجذر الفرعي يُشتق باستبدال (اء) بـ (ئ) لصيغ التاء ونا وتم.
 * أما الجذر الأصلي قبل الهمزة فيُستخدم للضمائر: هو، هي، هم.
 * اللواحق هنا مستقلة وليست قواعد تحويل للحروف.
 */
function transformAlifHamza(verb, slot) {
  const roots = ["ساء", "شاء", "جاء", "أضاء"];
  if (verb == null) return roots;
  if (!roots.includes(verb)) return [];

  const stem = verb.slice(0, -1);
  const derivedStem = verb.slice(0, -2) + "ئ";
  const suffixes = {
    ta: derivedStem + "ت",
    feminineTi: derivedStem + "تي",
    na: derivedStem + "نا",
    tum: derivedStem + "تم",
    masculine: stem + "ء",
    feminineTa: stem + "ءت",
    wa: stem + "ؤوا"
  };
  return Object.prototype.hasOwnProperty.call(suffixes, slot)
    ? [suffixes[slot]]
    : [];
}
/* مجموعة انـ التابعة لأفعال الألف والهمزة؛ لا توجد أصول معتمدة حالياً. */
function getAlifHamzaInForms() { return []; }
function transformAlifHamzaIn() { return []; }


/*
 * مجموعات انـ مفصولة حسب نوع الفعل؛ كل مجموعة تستمد أصولها من دالتها الأصلية.
 */
function getInFormGroups() {
  return {
    sound: getSoundInForms(),
    hollow: getHollowInForms(),
    finalWeak: getFinalWeakInForms(),
    doubled: getDoubledInForms(),
    dialectSpecial: getDialectSpecialInForms(),
    irregular: getIrregularInForms(),
    alifHamza: getAlifHamzaInForms()
  };
}

/** تُستخرج قوائم الأصول من الدوال نفسها، دون الرجوع إلى ملف JSON. */
export function getVerbGroups() {
  return {
    sound: transformSound(),
    hollow: transformHollow(),
    finalWeak: transformFinalWeak(),
    doubled: transformDoubled(),
    dialectSpecial: transformDialectSpecial(),
    irregular: transformIrregular(),
    alifHamza: transformAlifHamza()
  };
}

export function getBaseVerbs() {
  return getVerbGroups();
}

function findGroup(verb) {
  const groups = getVerbGroups();
  for (const [group, roots] of Object.entries(groups)) {
    if (roots.includes(verb)) return group;
  }
  return null;
}

/** توليد صيغ فعل واحد من أصله، دون البحث في JSON أو قراءة forms. */
/**
 * مولّد صيغ «انـ» لفعل أصلي واحد.
 * لا يعمل إلا إذا كان الأصل مدرجاً في مجموعة القبول الخاصة بقسمه.
 * يستدعي دالة التصريف التابعة للقسم نفسه لتوليد صيغ الضمائر.
 */
export function suggestInForms(verb) {
  // الأفعال التي تبدأ أصلاً بـ«انـ» أفعال مستقلة: تُصرّف مع الضمائر، ولا يُضاف إليها «انـ» مرة أخرى.
  if (typeof verb === "string" && verb.startsWith("ان")) return [];

  const group = findGroup(verb);
  const transforms = {
    sound: { fn: transformSoundIn, suffixes: SLOTS },
    hollow: { fn: transformHollowIn, suffixes: SLOTS },
    finalWeak: { fn: transformFinalWeakIn, suffixes: FINAL_WEAK_SUFFIXES },
    doubled: { fn: transformDoubledIn, suffixes: SLOTS },
    dialectSpecial: { fn: transformDialectSpecialIn, suffixes: SLOTS },
    irregular: { fn: transformIrregularIn, suffixes: SLOTS },
    alifHamza: { fn: transformAlifHamzaIn, suffixes: SLOTS }
  };
  const config = transforms[group];
  if (!config) return [];
  return [
    ...config.fn(verb),
    ...config.suffixes.flatMap(suffix => config.fn(verb, suffix))
  ];
}

export function suggestVerbForms(verb) {
  const group = findGroup(verb);
  if (!group) return [];

  if (group === "alifHamza") {
    return ["masculine", "ta", "feminineTi", "feminineTa", "na", "wa", "tum"]
      .flatMap(slot => transformAlifHamza(verb, slot));
  }

  if (group === "finalWeak") {
    const ordinary = FINAL_WEAK_SUFFIXES.flatMap(suffix => transformFinalWeak(verb, suffix));
    return [...new Set([...ordinary, ...suggestInForms(verb)])];
  }

  const transforms = {
    sound: transformSound,
    hollow: transformHollow,
    doubled: transformDoubled,
    dialectSpecial: transformDialectSpecial,
    irregular: transformIrregular,
    alifHamza: transformAlifHamza
  };
  const ordinary = SLOTS.flatMap(slot => transforms[group](verb, slot));
  return [...new Set([...ordinary, ...suggestInForms(verb)])];
}

/**
 * اقتراحات أثناء الكتابة:
 * يطابق النص مع الأصول والتصريفات المولّدة لحظياً.
 */
export function suggestVerbCandidates(prefix) {
  const groups = getVerbGroups();
  const candidates = [];
  const addIfMatches = word => {
    if (word.startsWith(prefix) && !candidates.includes(word)) candidates.push(word);
  };


  for (const [group, roots] of Object.entries(groups)) {
    for (const root of roots) {
      if (group === "alifHamza") {
        // عند كتابة الجزء قبل الهمزة: الأصل، شاءت، شاؤوا.
        // عند كتابة الهمزة على نبرة: صيغ التاء ونا وتم من الجذر الفرعي.
        addIfMatches(root);
        for (const slot of ["feminineTa", "wa"]) {
          addIfMatches(transformAlifHamza(root, slot)[0]);
        }
        for (const slot of ["ta", "feminineTi", "na", "tum"]) {
          addIfMatches(transformAlifHamza(root, slot)[0]);
        }
        continue;
      }

      if (group === "hollow") {
        // الأصل بالألف: اقتراحات الضميرين اللذين يحتفظان بالألف فقط.
        addIfMatches(root);
        addIfMatches(transformHollow(root, "feminineTa")[0]);
        addIfMatches(transformHollow(root, "wa")[0]);

        // أصل فرعي مخفي بعد حذف ألف الوسط؛ لا يظهر كفعل مستقل.
        // تُولّد منه اقتراحات بقية الضمائر فقط.
        const derivedRoot = removeHollowAlif(root);
        for (const slot of SLOTS) {
          if (slot === "feminineTa" || slot === "wa") continue;
          addIfMatches(derivedRoot + SUFFIXES[slot]);
        }
        const linked = transformHollowIn(root);
        for (const form of linked) addIfMatches(form);
        for (const slot of SLOTS) {
          for (const form of transformHollowIn(root, slot)) addIfMatches(form);
        }
        continue;
      }

      addIfMatches(root);
      for (const form of suggestVerbForms(root)) addIfMatches(form);
    }
  }
  return candidates;
}

export function getVerbFunctionLists() {
  return {
    groups: getVerbGroups(),
    inFormGroups: getInFormGroups(),
    suffixes: SUFFIXES,
    finalWeakSuffixes: FINAL_WEAK_SUFFIXES
  };
}
