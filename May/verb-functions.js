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
const FINAL_WEAK_SUFFIXES = ["يت", "ت", "وا", "ينا", "يتي", "تم", "توا"];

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
  "نسي",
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
  "أضاف",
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
  "حجّ",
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
  "انفجر",
  "انسكب",
  "انحرق",
  "احترق",
  "تسرب",
  "انقلب",
  "انشغل",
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
  "انجذب",
  "انصرف",
  "انشق",
  "انفرج",
  "انخنق",
  "انحصر",
  "انذهل",
  "انبنى",
  "انبعث",
  "انبتر",
  "انفرط",
  "انفرش",
  "انعدم",
  "انحرم",
  "انحفظ",
  "انخلط",
  "انجمع",
  "انفرق",
  "انضغط",
  "انطحن",
  "انكتم",
  "انحبس",
  "انطرد",
  "انسمع",
  "انذكر",
  "انرسل",
  "انعمل",
  "انهمر",
  "انهمك",
  "انغمس",
  "انخرط",
  "انكفأ",
  "انصاع",
  "انقاد",
  "انحجب",
  "انقشع",
  "انفرد",
  "انفك",
  "انسلخ",
  "انقذف",
  "انطبع",
  "انضبط",
  "انقتل",
];
  if (verb == null) return roots;
  if (!roots.includes(verb) || !SUFFIXES[slot]) return [];
  return [verb + SUFFIXES[slot]];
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
  "انشاف",
  "انقال",
  "انباع",
  "انضاف",
];
  if (verb == null) return roots;
  if (!roots.includes(verb) || !SUFFIXES[slot]) return [];

  const derivedRoot = removeHollowAlif(verb);
  const keepOriginalFor = ["feminineTa", "wa"];
  const stem = keepOriginalFor.includes(slot) ? verb : derivedRoot;
  return [stem + SUFFIXES[slot]];
}

/* 3) معتل الآخر: تُحذف ى، ثم تُضاف النهاية المناسبة. */
function transformFinalWeak(verb, suffix) {
  const roots = [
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
  "حمى",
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
  "انمحى",
  "اننسى",
  "انشرى",
  "انحكى",
  "انثنى",
  "انزوى",
  "انبرى",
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

/*
 * 4) المضاعف: قاعدة موحدة للمجموعة، مع اقتراح صيغ الياء البديلة.
 * لا توجد قوائم استثناءات داخلية لكل فعل.
 */
function withoutShadda(verb) {
  return verb.replaceAll("ّ", "");
}

function transformDoubled(verb, slot) {
  const roots = [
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
  "انشدّ",
  "انحلّ",
  "انسلّ",
  "انكفّ",
];
  if (verb == null) return roots;
  if (!roots.includes(verb) || !SUFFIXES[slot]) return [];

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

/* 5) الأفعال اللهجية الخاصة: الأصول داخل الدالة نفسها. */
function transformDialectSpecial(verb, slot) {
  const roots = [
  "راح"
];
  if (verb == null) return roots;
  if (!roots.includes(verb) || !SUFFIXES[slot]) return [];
  const stem = ["ta", "feminineTi", "na", "tum", "tuwa"].includes(slot) ? "رح" : "راح";
  return [stem + SUFFIXES[slot]];
}

/* 6) الأفعال غير المنتظمة: الأصول داخل الدالة نفسها. */
function transformIrregular(verb, slot) {
  const roots = [
  ];
  if (verb == null) return roots;
  if (!roots.includes(verb) || !SUFFIXES[slot]) return [];
  const stems = {
    ta: "جي", feminineTi: "جي", feminineTa: "ج",
    na: "جي", wa: "ج", tum: null, tuwa: "جي"
  };
  const stem = stems[slot];
  return stem == null ? [] : [stem + SUFFIXES[slot]];
}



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

/*
 * دالة مستقلة للصيغ اللهجية التي تبدأ بـ(انـ).
 * كل مدخل يربط الأصل بصيغته؛ وتُولّد ضمائر الماضي من الصيغة نفسها.
 * لا تُكرر الصيغة ضمن مجموعات الأفعال الأصلية.
 */
function getDialectalInForms() {
  return [
    { root: "فتح", form: "انفتح" },
    { root: "قفل", form: "انقفل" },
    { root: "كسر", form: "انكسر" },
    { root: "مسح", form: "انمسح" },
    { root: "حذف", form: "انحذف" },
    { root: "ربط", form: "انربط" },
    { root: "غسل", form: "انغسل" },
    { root: "طبخ", form: "انطبخ" },
    { root: "حط", form: "انحط" },
    { root: "شال", form: "انشال" },
    { root: "قطع", form: "انقطع" },
    { root: "جرح", form: "انجرح" },
    { root: "حجز", form: "انحجز" },
    { root: "كشف", form: "انكشف" },
    { root: "عرف", form: "انعرف" },
    { root: "فهم", form: "انفهم" },
    { root: "كتب", form: "انكتب" },
    { root: "قرأ", form: "انقرأ" },
    { root: "طلب", form: "انطلب" },
    { root: "مسك", form: "انمسك" },
    { root: "ترك", form: "انترك" },
    { root: "شرب", form: "انشرب" },
    { root: "لبس", form: "انلبس" }
  ];
}

function transformDialectalInForm(form, slot) {
  if (!SUFFIXES[slot]) return [];
  return [form + SUFFIXES[slot]];
}

function suggestDialectalInForms(pair) {
  return [
    pair.form,
    ...SLOTS.flatMap(slot => transformDialectalInForm(pair.form, slot))
  ];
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
export function suggestVerbForms(verb) {
  const group = findGroup(verb);
  if (!group) return [];

  if (group === "alifHamza") {
    return ["masculine", "ta", "feminineTi", "feminineTa", "na", "wa", "tum"]
      .flatMap(slot => transformAlifHamza(verb, slot));
  }

  if (group === "finalWeak") {
    return [...new Set(FINAL_WEAK_SUFFIXES.flatMap(suffix =>
      transformFinalWeak(verb, suffix)
    ))];
  }

  const transforms = {
    sound: transformSound,
    hollow: transformHollow,
    doubled: transformDoubled,
    dialectSpecial: transformDialectSpecial,
    irregular: transformIrregular,
    alifHamza: transformAlifHamza
  };
  return [...new Set(SLOTS.flatMap(slot => transforms[group](verb, slot)))];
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

  // الصيغ اللهجية المرتبطة بأصولها: الأصل محفوظ في مجموعته،
  // والصيغة مع ضمائر الماضي تُدار من الدالة المستقلة.
  for (const pair of getDialectalInForms()) {
    for (const form of suggestDialectalInForms(pair)) addIfMatches(form);
  }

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
    dialectalInForms: getDialectalInForms(),
    suffixes: SUFFIXES,
    finalWeakSuffixes: FINAL_WEAK_SUFFIXES
  };
}
